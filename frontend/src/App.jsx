import React, { useState } from 'react';
import { Send, User, Bot, LayoutDashboard, Calendar, FileText, BarChart3, Settings, BookOpen } from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';

const Sidebar = ({ activeTab, setActiveTab }) => {
  const menuItems = [
    { id: 'chat', icon: Bot, label: 'AI Tutor' },
    { id: 'dashboard', icon: LayoutDashboard, label: 'Dashboard' },
    { id: 'planner', icon: Calendar, label: 'Study Planner' },
    { id: 'notes', icon: FileText, label: 'Notes' },
    { id: 'analytics', icon: BarChart3, label: 'Analytics' },
  ];

  return (
    <div className="sidebar">
      <div className="logo mb-8">
        <h1 className="gradient-text font-bold text-2xl">LearnIQ AI</h1>
      </div>
      <div className="space-y-4">
        {menuItems.map((item) => (
          <button
            key={item.id}
            onClick={() => setActiveTab(item.id)}
            className={`w-full flex items-center gap-3 p-3 rounded-xl transition-all ${
              activeTab === item.id ? 'bg-indigo-600/20 text-indigo-400' : 'hover:bg-white/5'
            }`}
          >
            <item.icon size={20} />
            <span className="font-medium">{item.label}</span>
          </button>
        ))}
      </div>
    </div>
  );
};

const ChatView = () => {
  const [messages, setMessages] = useState([
    { role: 'assistant', content: 'Hello! I am your LearnIQ AI Tutor. How can I help you today? I can solve math problems, explain physics, or help with your B.Tech CS subjects.' }
  ]);
  const [input, setInput] = useState('');

  const handleSend = () => {
    if (!input.trim()) return;
    setMessages([...messages, { role: 'user', content: input }]);
    setInput('');
    // Simulate AI response
    setTimeout(() => {
      setMessages(prev => [...prev, { role: 'assistant', content: 'That is a great question! Let me break that down for you...' }]);
    }, 1000);
  };

  return (
    <div className="flex-1 flex flex-col">
      <div className="chat-container">
        {messages.map((msg, i) => (
          <motion.div
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            key={i}
            className={`flex gap-4 max-w-3xl ${msg.role === 'user' ? 'ml-auto flex-row-reverse' : ''}`}
          >
            <div className={`p-2 rounded-lg ${msg.role === 'user' ? 'bg-indigo-600' : 'bg-white/5'}`}>
              {msg.role === 'user' ? <User size={20} /> : <Bot size={20} />}
            </div>
            <div className={`p-4 rounded-2xl ${msg.role === 'user' ? 'bg-indigo-600 text-white' : 'glass-card'}`}>
              {msg.content}
            </div>
          </motion.div>
        ))}
      </div>
      <div className="input-area">
        <div className="search-bar">
          <input
            placeholder="Ask anything (e.g., 'Explain Quantum Physics' or 'Solve x^2 + 5x + 6 = 0')"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyPress={(e) => e.key === 'Enter' && handleSend()}
          />
          <button onClick={handleSend} className="p-2 hover:bg-white/10 rounded-lg">
            <Send size={20} className="text-indigo-400" />
          </button>
        </div>
      </div>
    </div>
  );
};

const App = () => {
  const [activeTab, setActiveTab] = useState('chat');

  return (
    <div className="flex h-screen">
      <Sidebar activeTab={activeTab} setActiveTab={setActiveTab} />
      <main className="main-content">
        <header className="p-6 border-b border-white/5 flex justify-between items-center">
          <h2 className="text-xl font-semibold capitalize">{activeTab}</h2>
          <div className="flex items-center gap-4">
            <div className="text-right">
              <p className="text-sm font-medium">B.Tech - Year 3</p>
              <p className="text-xs text-secondary">CS Engineering</p>
            </div>
            <div className="w-10 h-10 rounded-full bg-indigo-600 flex items-center justify-center">
              <User size={24} />
            </div>
          </div>
        </header>
        {activeTab === 'chat' ? <ChatView /> : <div className="p-10 text-center text-secondary">Feature Coming Soon</div>}
      </main>
    </div>
  );
};

export default App;
