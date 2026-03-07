import { motion } from 'framer-motion';
import { Share2, Instagram, Twitter, Linkedin, Github, ExternalLink } from 'lucide-react';

export const Socials = () => {
  const socialKit = {
    handle: "@TechStackConf",
    colors: [
      { name: "Primary Indigo", hex: "#6366f1", class: "bg-primary-500" },
      { name: "Secondary Rose", hex: "#f43f5e", class: "bg-secondary-500" },
      { name: "Cyber Lime", hex: "#d9f99d", class: "bg-lime-200" },
      { name: "Deep Charcoal", hex: "#1e293b", class: "bg-slate-800" }
    ],
    fonts: ["Inter", "System Sans-Serif"],
    designLink: "https://www.canva.com/d/xsR4FXEUFDyzpeZ"
  };

  const platforms = [
    { name: 'Instagram', icon: Instagram, color: 'text-pink-500' },
    { name: 'Twitter / X', icon: Twitter, color: 'text-sky-500' },
    { name: 'LinkedIn', icon: Linkedin, color: 'text-blue-600' },
    { name: 'GitHub', icon: Github, color: 'text-slate-900 dark:text-white' }
  ];

  return (
    <div className="min-h-screen py-20 px-4 sm:px-6 lg:px-8 bg-slate-50 dark:bg-slate-950">
      <div className="max-w-4xl mx-auto">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          className="text-center mb-16"
        >
          <div className="inline-flex items-center justify-center p-3 bg-primary-100 dark:bg-primary-900/30 rounded-2xl mb-4">
            <Share2 className="h-8 w-8 text-primary-600 dark:text-primary-400" />
          </div>
          <h1 className="text-4xl font-extrabold text-slate-900 dark:text-white mb-4">
            Social Media Kit
          </h1>
          <p className="text-xl text-slate-600 dark:text-slate-400">
            Brand assets and social guidelines for TechStack 2026.
          </p>
        </motion.div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-8 mb-12">
          {/* Brand Visuals Card */}
          <motion.div
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ delay: 0.1 }}
            className="bg-white dark:bg-slate-900 p-8 rounded-3xl shadow-xl border border-slate-200 dark:border-slate-800"
          >
            <h2 className="text-2xl font-bold mb-6 flex items-center gap-2">
              <div className="w-2 h-8 bg-primary-500 rounded-full" />
              Visual Identity
            </h2>
            
            <div className="space-y-6">
              <div>
                <p className="text-sm font-medium text-slate-500 mb-3 uppercase tracking-wider">Colors</p>
                <div className="flex gap-3">
                  {socialKit.colors.map((color) => (
                    <div key={color.name} className="group relative">
                      <div className={`w-12 h-12 rounded-xl ${color.class} shadow-inner cursor-help`} />
                      <span className="absolute -bottom-8 left-1/2 -translate-x-1/2 text-[10px] font-bold opacity-0 group-hover:opacity-100 transition-opacity whitespace-nowrap bg-slate-800 text-white px-2 py-1 rounded">
                        {color.hex}
                      </span>
                    </div>
                  ))}
                </div>
              </div>

              <div>
                <p className="text-sm font-medium text-slate-500 mb-2 uppercase tracking-wider">Typography</p>
                <p className="text-2xl font-bold text-slate-900 dark:text-white">
                  {socialKit.fonts[0]}
                </p>
                <p className="text-slate-500">The primary face of the future.</p>
              </div>

              <div>
                <p className="text-sm font-medium text-slate-500 mb-2 uppercase tracking-wider">Canva Asset</p>
                <a 
                  href={socialKit.designLink}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="inline-flex items-center gap-2 text-primary-600 dark:text-primary-400 font-semibold hover:underline"
                >
                  View Techno Business Card <ExternalLink className="h-4 w-4" />
                </a>
              </div>
            </div>
          </motion.div>

          {/* Connect Card */}
          <motion.div
            initial={{ opacity: 0, x: 20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ delay: 0.2 }}
            className="bg-white dark:bg-slate-900 p-8 rounded-3xl shadow-xl border border-slate-200 dark:border-slate-800"
          >
            <h2 className="text-2xl font-bold mb-6 flex items-center gap-2">
              <div className="w-2 h-8 bg-secondary-500 rounded-full" />
              Connect
            </h2>
            <div className="mb-8">
              <p className="text-4xl font-black text-transparent bg-clip-text bg-gradient-to-r from-primary-600 to-secondary-500">
                {socialKit.handle}
              </p>
              <p className="text-slate-500 mt-1">Official event hashtag: #TechStack2026</p>
            </div>

            <div className="grid grid-cols-2 gap-4">
              {platforms.map((platform) => (
                <div 
                  key={platform.name}
                  className="flex items-center gap-3 p-4 rounded-2xl bg-slate-50 dark:bg-slate-800/50 hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors cursor-pointer group"
                >
                  <platform.icon className={`h-6 w-6 ${platform.color} group-hover:scale-110 transition-transform`} />
                  <span className="font-medium text-slate-700 dark:text-slate-300">{platform.name}</span>
                </div>
              ))}
            </div>
          </motion.div>
        </div>

        {/* Logo Section */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.3 }}
          className="bg-gradient-to-br from-primary-600 to-indigo-900 rounded-3xl p-12 text-center text-white overflow-hidden relative"
        >
          <div className="relative z-10">
            <img src="/logo.svg" alt="TechStack Logo" className="h-24 w-24 mx-auto mb-6 bg-white rounded-2xl p-2 shadow-2xl" />
            <h3 className="text-2xl font-bold mb-2">Official Event Logo</h3>
            <p className="text-indigo-100 mb-8 max-w-md mx-auto">
              Use the official logo for all shared content. Do not modify the colors or aspect ratio.
            </p>
            <button className="bg-white text-primary-600 px-8 py-3 rounded-full font-bold hover:bg-indigo-50 transition-colors shadow-lg">
              Download Asset Pack
            </button>
          </div>
          {/* Decorative circles */}
          <div className="absolute top-0 right-0 -translate-y-1/2 translate-x-1/2 w-64 h-64 bg-white/10 rounded-full blur-3xl" />
          <div className="absolute bottom-0 left-0 translate-y-1/2 -translate-x-1/2 w-64 h-64 bg-secondary-500/20 rounded-full blur-3xl" />
        </motion.div>
      </div>
    </div>
  );
};
