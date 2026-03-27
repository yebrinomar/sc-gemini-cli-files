from src.core.models import OrderEvent
from src.core.database import AsyncSessionLocal, OrderRecord
from src.core.event_bus import event_bus
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

async def save_order_event(event: OrderEvent):
    """Saves or updates an order in the database with race-condition protection."""
    async with AsyncSessionLocal() as session:
        try:
            async with session.begin():
                # Check if order exists
                stmt = select(OrderRecord).filter_by(order_id=event.order_id)
                result = await session.execute(stmt)
                order_record = result.scalar_one_or_none()
                
                side_val = event.side.value if hasattr(event.side, 'value') else str(event.side)
                status_val = event.status.value if hasattr(event.status, 'value') else str(event.status)

                if order_record:
                    # Update existing
                    order_record.status = status_val
                    order_record.price = event.price
                else:
                    # Create new
                    new_record = OrderRecord(
                        order_id=event.order_id,
                        symbol=event.symbol,
                        side=side_val,
                        quantity=event.quantity,
                        price=event.price,
                        status=status_val,
                        timestamp=event.timestamp
                    )
                    session.add(new_record)
            await session.commit()
        except IntegrityError:
            # If a race condition happened and another task inserted it, 
            # we retry the update in a fresh session
            await session.rollback()
            async with AsyncSessionLocal() as retry_session:
                async with retry_session.begin():
                    stmt = select(OrderRecord).filter_by(order_id=event.order_id)
                    res = await retry_session.execute(stmt)
                    record = res.scalar_one_or_none()
                    if record:
                        record.status = event.status.value if hasattr(event.status, 'value') else str(event.status)
                await retry_session.commit()

def init_db_logger():
    event_bus.subscribe(OrderEvent, save_order_event)
