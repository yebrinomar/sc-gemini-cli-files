export interface Session {
  id: string;
  title: string;
  speaker: string;
  category: 'Keynote' | 'Breakout' | 'Learning Lab' | 'Customer Story';
  day: 'Day 1' | 'Day 2' | 'Day 3';
  time: string;
  location: string;
  description: string;
  details?: {
    fullDescription: string;
    takeaways: string[];
    tracks: string[];
    level?: string;
    speakerBio?: string;
  };
}

export const SESSIONS: Session[] = [
  {
    id: 's1',
    title: 'The Future of AI is Here',
    speaker: 'Dr. Elena Rostova',
    category: 'Keynote',
    day: 'Day 1',
    time: '09:00 AM - 10:30 AM',
    location: 'Main Hall A',
    description: 'Groundbreaking advancements in AI technology and what lies ahead for the industry.',
    details: {
      fullDescription: 'Join our CEO for the opening keynote as we explore the groundbreaking advancements in AI technology and what lies ahead for the industry. This session covers generative models, autonomous agents, and the societal impact of widespread AI adoption.',
      takeaways: ['Understand the current state of AI', 'Future industry trends', 'Impact on business strategy'],
      tracks: ['AI', 'Strategy'],
      level: 'All Levels',
      speakerBio: 'Dr. Elena Rostova is the CEO of TechStack and a leading voice in AI research.'
    }
  },
  {
    id: 's2',
    title: 'End-to-End MLOps with Kubernetes',
    speaker: 'Marcus Chen',
    category: 'Learning Lab',
    day: 'Day 1',
    time: '09:00 AM - 11:00 AM',
    location: 'Lab C',
    description: 'Learn the entire MLOps lifecycle from data ingestion to deployment on Kubernetes.',
    details: {
      fullDescription: 'Learn the entire MLOps lifecycle. From data ingestion to model training, containerization, and deployment to a Kubernetes cluster. This hands-on lab will provide practical experience with modern tooling.',
      takeaways: ['ML pipeline automation', 'Kubernetes for ML', 'Model monitoring'],
      tracks: ['AI', 'DevOps'],
      level: 'Advanced',
      speakerBio: 'Marcus Chen is a Senior SRE with a focus on machine learning infrastructure.'
    }
  },
  {
    id: 's3',
    title: 'Micro-Frontends at Scale',
    speaker: 'Priya Patel',
    category: 'Breakout',
    day: 'Day 1',
    time: '11:00 AM - 12:00 PM',
    location: 'Room 101',
    description: 'Learn how to brand distributed niches effectively with micro-frontends.',
    details: {
      fullDescription: 'Managing large-scale frontend applications requires new architectures. This session explores how micro-frontends can enable independent teams to deliver value faster while maintaining a consistent user experience.',
      takeaways: ['Frontend architecture', 'Team independence', 'Shared component libraries'],
      tracks: ['Frontend'],
      level: 'Intermediate',
      speakerBio: 'Priya Patel is a Lead Frontend Engineer at a global fintech company.'
    }
  },
  {
    id: 's4',
    title: 'Real-Time Event Streaming with Kafka',
    speaker: 'Sarah Johnson',
    category: 'Breakout',
    day: 'Day 1',
    time: '11:00 AM - 01:00 PM',
    location: 'Room 201',
    description: 'Real-world case study on unleashing real-time initiatives with Apache Kafka.',
    details: {
      fullDescription: 'A real-world case study on unleashing real-time initiatives. We will dive into how to build resilient, high-throughput event-driven systems that power modern applications.',
      takeaways: ['Event-driven architecture', 'Kafka best practices', 'Stream processing patterns'],
      tracks: ['Backend'],
      level: 'Intermediate',
      speakerBio: 'Sarah Johnson is a distributed systems architect and Kafka contributor.'
    }
  },
  {
    id: 's5',
    title: 'Building Ethical AI Systems',
    speaker: 'Prof. Emily Carter',
    category: 'Keynote',
    day: 'Day 2',
    time: '09:00 AM - 10:00 AM',
    location: 'Main Hall A',
    description: 'Importance of ethics in AI development, ensuring safety, fairness, and transparency.',
    details: {
      fullDescription: 'A deep dive into the importance of ethics in AI development, ensuring safety, fairness, and transparency. As AI becomes more integrated into society, building trust through responsible engineering is paramount.',
      takeaways: ['Bias mitigation', 'Explainable AI', 'Regulatory landscape'],
      tracks: ['AI', 'Strategy'],
      level: 'All Levels',
      speakerBio: 'Prof. Emily Carter is a researcher and advocate for responsible technology.'
    }
  },
  {
    id: 's6',
    title: 'Personalization at Scale with AI',
    speaker: 'Maria Hernandez',
    category: 'Learning Lab',
    day: 'Day 2',
    time: '09:00 AM - 11:00 AM',
    location: 'Lab C',
    description: 'Streamlining B2C experiences with AI-driven personalization techniques.',
    details: {
      fullDescription: 'Streamlining B2C experiences lab. This session focuses on using recommendation engines and user behavior modeling to create highly personalized digital experiences at scale.',
      takeaways: ['Recommender systems', 'User behavior analysis', 'A/B testing for AI'],
      tracks: ['AI', 'Frontend'],
      level: 'Intermediate',
      speakerBio: 'Maria Hernandez leads the personalization team at a major e-commerce platform.'
    }
  },
  {
    id: 's7',
    title: 'Edge AI: Running Models Locally',
    speaker: 'Susan Taylor',
    category: 'Breakout',
    day: 'Day 2',
    time: '01:00 PM - 02:00 PM',
    location: 'Room 102',
    description: 'Redefining world-class bandwidth standards by running AI models at the edge.',
    details: {
      fullDescription: 'Redefining world-class bandwidth standards. Learn how to optimize and deploy machine learning models on edge devices to reduce latency and improve privacy.',
      takeaways: ['Model quantization', 'On-device inference', 'Privacy-first AI'],
      tracks: ['AI', 'Mobile'],
      level: 'Advanced',
      speakerBio: 'Susan Taylor is an embedded systems expert and AI researcher.'
    }
  },
  {
    id: 's8',
    title: 'Scaling Rust for Web Services',
    speaker: 'Laura Martin',
    category: 'Learning Lab',
    day: 'Day 3',
    time: '09:00 AM - 11:00 AM',
    location: 'Lab C',
    description: 'Scaling next-generation e-business strategies with the Rust programming language.',
    details: {
      fullDescription: 'Scaling next-generation e-business strategies. Discover why Rust is becoming the language of choice for building safe, high-performance web services and how to adopt it in your organization.',
      takeaways: ['Memory safety in Rust', 'High-performance concurrency', 'Web framework ecosystem'],
      tracks: ['Backend'],
      level: 'Intermediate',
      speakerBio: 'Laura Martin is a principal engineer and advocate for systems programming.'
    }
  },
  {
    id: 's9',
    title: 'Multi-Cloud Infrastructure Management',
    speaker: 'Amara Okafor',
    category: 'Breakout',
    day: 'Day 3',
    time: '02:30 PM - 03:30 PM',
    location: 'Room 103',
    description: 'Engaging distributed infrastructures at scale with multi-cloud strategies.',
    details: {
      fullDescription: 'Engaging distributed infrastructures at scale. This session covers the tools and processes needed to manage complex infrastructure across multiple cloud providers efficiently.',
      takeaways: ['Cloud-agnostic tooling', 'Infrastructure as Code', 'Cost optimization'],
      tracks: ['DevOps', 'Cloud'],
      level: 'Intermediate',
      speakerBio: 'Amara Okafor is a cloud architect specializing in hybrid environments.'
    }
  },
  {
    id: 's10',
    title: 'Accessibility in Modern Web Apps',
    speaker: 'Tariq Al-Fayed',
    category: 'Breakout',
    day: 'Day 3',
    time: '02:30 PM - 03:30 PM',
    location: 'Room 203',
    description: 'Re-intermediating rich communities for growth through inclusive web design.',
    details: {
      fullDescription: 'Re-intermediating rich communities for growth. Learn how to build web applications that are accessible to everyone, ensuring compliance with global standards and improving UX for all users.',
      takeaways: ['WCAG 2.1 compliance', 'Assistive technology testing', 'Inclusive design patterns'],
      tracks: ['Frontend'],
      level: 'Beginner',
      speakerBio: 'Tariq Al-Fayed is an accessibility consultant and frontend developer.'
    }
  }
];
