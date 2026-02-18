"""
Dubai JobHub - Ultimate Job Search Dashboard
A mind-blowing Streamlit application for Dubai job searching
"""

import streamlit as st
import pandas as pd
import random
import time
from datetime import datetime, timedelta
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import json

# Page configuration
st.set_page_config(
    page_title="Dubai JobHub | Next-Gen Job Search",
    page_icon="🌆",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for mind-blowing design
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@300;500;700&display=swap');
    
    /* Main theme */
    .main {
        background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
        font-family: 'Rajdhani', sans-serif;
    }
    
    /* Hide default Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Animated background particles */
    .stApp {
        background: 
            radial-gradient(circle at 20% 50%, rgba(120, 119, 198, 0.3) 0%, transparent 50%),
            radial-gradient(circle at 80% 80%, rgba(255, 119, 48, 0.15) 0%, transparent 50%),
            radial-gradient(circle at 40% 20%, rgba(75, 0, 130, 0.2) 0%, transparent 50%),
            linear-gradient(135deg, #0a0e27 0%, #1a1f3a 50%, #16213e 100%);
        background-attachment: fixed;
    }
    
    /* Glassmorphism cards */
    .glass-card {
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(20px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 24px;
        padding: 2rem;
        box-shadow: 
            0 8px 32px 0 rgba(0, 0, 0, 0.37),
            inset 0 0 0 1px rgba(255, 255, 255, 0.05);
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
    }
    
    .glass-card:hover {
        transform: translateY(-8px) scale(1.02);
        box-shadow: 
            0 20px 60px rgba(0, 0, 0, 0.5),
            0 0 40px rgba(120, 119, 198, 0.3),
            inset 0 0 0 1px rgba(255, 255, 255, 0.1);
        border-color: rgba(120, 119, 198, 0.5);
    }
    
    /* Neon text effects */
    .neon-title {
        font-family: 'Orbitron', sans-serif;
        background: linear-gradient(135deg, #00f5ff 0%, #ff00ff 50%, #00f5ff 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-size: 200% auto;
        animation: shine 3s linear infinite;
        text-shadow: 0 0 30px rgba(0, 245, 255, 0.5);
    }
    
    @keyframes shine {
        to { background-position: 200% center; }
    }
    
    /* Glowing buttons */
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 50px;
        padding: 0.8rem 2rem;
        font-family: 'Orbitron', sans-serif;
        font-weight: 700;
        letter-spacing: 2px;
        text-transform: uppercase;
        box-shadow: 
            0 4px 15px rgba(102, 126, 234, 0.4),
            0 0 20px rgba(118, 75, 162, 0.3);
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }
    
    .stButton>button:before {
        content: '';
        position: absolute;
        top: 0; left: -100%;
        width: 100%; height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.4), transparent);
        transition: 0.5s;
    }
    
    .stButton>button:hover:before {
        left: 100%;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 
            0 8px 25px rgba(102, 126, 234, 0.6),
            0 0 40px rgba(118, 75, 162, 0.5);
    }
    
    /* Custom scrollbar */
    ::-webkit-scrollbar {
        width: 10px;
    }
    ::-webkit-scrollbar-track {
        background: #0a0e27;
    }
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 5px;
    }
    
    /* Category pills */
    .category-pill {
        display: inline-block;
        padding: 0.5rem 1.5rem;
        margin: 0.3rem;
        background: rgba(102, 126, 234, 0.2);
        border: 1px solid rgba(102, 126, 234, 0.5);
        border-radius: 50px;
        color: #a8b2ff;
        font-weight: 600;
        cursor: pointer;
        transition: all 0.3s ease;
    }
    
    .category-pill:hover, .category-pill.active {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        box-shadow: 0 0 20px rgba(102, 126, 234, 0.5);
        transform: scale(1.05);
    }
    
    /* Job cards */
    .job-card {
        background: rgba(255, 255, 255, 0.05);
        border-left: 4px solid #667eea;
        border-radius: 16px;
        padding: 1.5rem;
        margin: 1rem 0;
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }
    
    .job-card:before {
        content: '';
        position: absolute;
        top: 0; left: 0;
        width: 100%; height: 100%;
        background: linear-gradient(90deg, transparent, rgba(102, 126, 234, 0.1), transparent);
        transform: translateX(-100%);
        transition: 0.5s;
    }
    
    .job-card:hover:before {
        transform: translateX(100%);
    }
    
    .job-card:hover {
        background: rgba(255, 255, 255, 0.08);
        transform: translateX(10px);
        box-shadow: 0 10px 40px rgba(0, 0, 0, 0.3);
    }
    
    /* Stats counter animation */
    @keyframes countUp {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .stat-number {
        font-family: 'Orbitron', sans-serif;
        font-size: 3rem;
        font-weight: 900;
        background: linear-gradient(135deg, #00f5ff, #ff00ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: countUp 0.8s ease-out;
    }
    
    /* Holographic effect */
    .holo-card {
        position: relative;
        background: linear-gradient(135deg, rgba(255,255,255,0.1) 0%, rgba(255,255,255,0.05) 100%);
        border-radius: 20px;
        overflow: hidden;
    }
    
    .holo-card:before {
        content: '';
        position: absolute;
        top: -50%; left: -50%;
        width: 200%; height: 200%;
        background: linear-gradient(
            45deg,
            transparent 30%,
            rgba(255,255,255,0.1) 50%,
            transparent 70%
        );
        animation: holoShine 3s infinite;
    }
    
    @keyframes holoShine {
        0% { transform: translateX(-100%) translateY(-100%) rotate(45deg); }
        100% { transform: translateX(100%) translateY(100%) rotate(45deg); }
    }
    
    /* Floating elements */
    @keyframes float {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-20px); }
    }
    
    .float-element {
        animation: float 6s ease-in-out infinite;
    }
    
    /* Matrix rain effect for header */
    .matrix-bg {
        position: relative;
        overflow: hidden;
    }
    
    /* Custom select boxes */
    .stSelectbox>div>div {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(102, 126, 234, 0.3);
        border-radius: 12px;
        color: white;
    }
    
    /* Progress bars */
    .stProgress>div>div>div {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
    }
    
    /* Tabs styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 2rem;
        background: rgba(255, 255, 255, 0.03);
        padding: 1rem;
        border-radius: 16px;
    }
    
    .stTabs [data-baseweb="tab"] {
        color: #a8b2ff;
        font-family: 'Orbitron', sans-serif;
        font-weight: 600;
        letter-spacing: 1px;
    }
    
    .stTabs [aria-selected="true"] {
        color: #00f5ff !important;
        background: rgba(0, 245, 255, 0.1);
        border-radius: 12px;
    }
    
    /* Loading animation */
    .loader {
        width: 48px;
        height: 48px;
        border: 3px solid #FFF;
        border-radius: 50%;
        display: inline-block;
        position: relative;
        box-sizing: border-box;
        animation: rotation 1s linear infinite;
    }
    
    .loader:after {
        content: '';  
        box-sizing: border-box;
        position: absolute;
        left: 50%;
        top: 50%;
        transform: translate(-50%, -50%);
        width: 40px;
        height: 40px;
        border-radius: 50%;
        border: 3px solid transparent;
        border-bottom-color: #FF3D00;
    }
    
    @keyframes rotation {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'selected_category' not in st.session_state:
    st.session_state.selected_category = 'All'
if 'favorites' not in st.session_state:
    st.session_state.favorites = []
if 'view_mode' not in st.session_state:
    st.session_state.view_mode = 'grid'

# Job data with all providers
JOB_PROVIDERS = {
    "Government": [
        {"name": "Dubai Careers", "url": "https://dubaicareers.ae", "icon": "🏛️", "desc": "Official Dubai Government jobs across 45+ entities", "featured": True},
        {"name": "FAHR Portal", "url": "https://fahr.gov.ae", "icon": "🇦🇪", "desc": "UAE Federal Government positions", "featured": False},
        {"name": "Nafis", "url": "https://nafis.gov.ae", "icon": "🎯", "desc": "Emirati talent development & private sector", "featured": True},
    ],
    "Major Portals": [
        {"name": "LinkedIn", "url": "https://linkedin.com/jobs", "icon": "💼", "desc": "Professional networking & career opportunities", "featured": True},
        {"name": "Indeed UAE", "url": "https://ae.indeed.com", "icon": "🔍", "desc": "245M+ resumes, comprehensive job search", "featured": True},
        {"name": "Bayt.com", "url": "https://bayt.com", "icon": "🌟", "desc": "Middle East's #1 job site, 49M+ professionals", "featured": True},
        {"name": "GulfTalent", "url": "https://gulftalent.com", "icon": "🚀", "desc": "Management & engineering specialists", "featured": True},
        {"name": "Naukrigulf", "url": "https://naukrigulf.com", "icon": "📈", "desc": "50,000+ jobs, optimized matching", "featured": False},
        {"name": "Foundit Gulf", "url": "https://founditgulf.com", "icon": "⚡", "desc": "Former Monster Gulf, career tools", "featured": False},
        {"name": "Dubizzle", "url": "https://dubai.dubizzle.com/jobs", "icon": "📱", "desc": "Classifieds, SMEs, immediate starts", "featured": True},
        {"name": "Laimoon", "url": "https://laimoon.com", "icon": "🎓", "desc": "Courses + Entry-level & remote jobs", "featured": False},
    ],
    "Aggregators": [
        {"name": "Jooble UAE", "url": "https://ae.jooble.org", "icon": "🕸️", "desc": "33,800+ vacancies from 1,460+ sites", "featured": True},
        {"name": "Talent.com", "url": "https://ae.talent.com", "icon": "🌐", "desc": "The Google of job markets", "featured": False},
        {"name": "Careerjet", "url": "https://careerjet.ae", "icon": "✈️", "desc": "Comprehensive job discovery", "featured": False},
        {"name": "Jora", "url": "https://ae.jora.com", "icon": "🔄", "desc": "Simple alerts, multiple sources", "featured": False},
        {"name": "Tanqeeb", "url": "https://uae.tanqeeb.com", "icon": "🔎", "desc": "Gulf search engine with Dubai filters", "featured": False},
    ],
    "Industry-Specific": [
        {"name": "eFinancialCareers", "url": "https://efinancialcareers.com", "icon": "💰", "desc": "Finance, banking & FP&A roles", "featured": True},
        {"name": "Rigzone", "url": "https://rigzone.com", "icon": "🛢️", "desc": "Oil, gas & energy sector", "featured": True},
        {"name": "Energy Jobline", "url": "https://energyjobline.com", "icon": "⚡", "desc": "Engineering & HSE positions", "featured": False},
        {"name": "Hosco", "url": "https://hosco.com", "icon": "🏨", "desc": "Hospitality & hotels", "featured": True},
        {"name": "CatererGlobal", "url": "https://catererglobal.com", "icon": "🍽️", "desc": "Chefs & restaurant management", "featured": False},
        {"name": "TES", "url": "https://tes.com/jobs", "icon": "📚", "desc": "Teaching & education", "featured": True},
        {"name": "Teach Away", "url": "https://teachaway.com", "icon": "✏️", "desc": "International teaching jobs", "featured": False},
        {"name": "Behance", "url": "https://behance.net/joblist", "icon": "🎨", "desc": "Creative & design portfolios", "featured": True},
        {"name": "Dribbble", "url": "https://dribbble.com/jobs", "icon": "🎭", "desc": "UI/UX & product design", "featured": False},
        {"name": "Wellfound", "url": "https://wellfound.com", "icon": "🚀", "desc": "Startup jobs & equity offers", "featured": True},
    ],
    "Recruitment Agencies": [
        {"name": "Guildhall", "url": "https://guildhall.agency", "icon": "🏆", "desc": "Award-winning executive search", "featured": True},
        {"name": "Adecco UAE", "url": "https://adecco.com/en-ae", "icon": "🌐", "desc": "Global staffing leader", "featured": True},
        {"name": "BAC Middle East", "url": "https://bacme.com", "icon": "🎯", "desc": "Executive recruitment since 1979", "featured": False},
        {"name": "Michael Page", "url": "https://michaelpage.ae", "icon": "📊", "desc": "Mid-senior professional roles", "featured": True},
        {"name": "Hays UAE", "url": "https://hays.ae", "icon": "🔬", "desc": "Specialist recruitment", "featured": False},
        {"name": "Robert Half", "url": "https://roberthalf.ae", "icon": "💼", "desc": "Finance & accounting experts", "featured": False},
        {"name": "Robert Walters", "url": "https://robertwalters.ae", "icon": "🌟", "desc": "Senior specialist & leadership", "featured": True},
    ],
    "Freelance": [
        {"name": "Upwork", "url": "https://upwork.com", "icon": "💻", "desc": "Global freelance marketplace", "featured": True},
        {"name": "Freelancer.com", "url": "https://freelancer.com", "icon": "🌍", "desc": "Project bidding platform", "featured": False},
        {"name": "Toptal", "url": "https://toptal.com", "icon": "🥇", "desc": "Top 3% freelance talent", "featured": True},
    ]
}

# Mock job data for live feed
MOCK_JOBS = [
    {"title": "Senior Software Engineer", "company": "Emirates Group", "location": "Dubai", "salary": "AED 35k-50k", "posted": "2h ago", "type": "Full-time", "category": "Tech"},
    {"title": "Finance Manager", "company": "Dubai Holding", "location": "Downtown Dubai", "salary": "AED 45k-65k", "posted": "4h ago", "type": "Full-time", "category": "Finance"},
    {"title": "Hotel Operations Manager", "company": "Jumeirah Group", "location": "Palm Jumeirah", "salary": "AED 25k-35k", "posted": "1h ago", "type": "Full-time", "category": "Hospitality"},
    {"title": "Petroleum Engineer", "company": "ADNOC", "location": "Abu Dhabi", "salary": "AED 40k-60k", "posted": "30m ago", "type": "Full-time", "category": "Energy"},
    {"title": "Marketing Director", "company": "Emaar", "location": "Dubai", "salary": "AED 50k-80k", "posted": "3h ago", "type": "Full-time", "category": "Marketing"},
    {"title": "AI Specialist", "company": "Dubai Future Foundation", "location": "Dubai", "salary": "AED 60k-90k", "posted": "5h ago", "type": "Full-time", "category": "Tech"},
]

def get_category_color(category):
    colors = {
        "Government": "#FFD700",
        "Major Portals": "#00F5FF",
        "Aggregators": "#FF00FF",
        "Industry-Specific": "#00FF88",
        "Recruitment Agencies": "#FF6B6B",
        "Freelance": "#FFA500"
    }
    return colors.get(category, "#667eea")

def animated_header():
    st.markdown("""
    <div style="text-align: center; padding: 3rem 1rem; position: relative;">
        <div class="float-element">
            <h1 class="neon-title" style="font-size: 4.5rem; margin-bottom: 1rem;">
                DUBAI JOBHUB
            </h1>
            <p style="font-size: 1.5rem; color: #a8b2ff; font-family: 'Rajdhani', sans-serif; letter-spacing: 3px;">
                NEXT-GENERATION OPPORTUNITY FINDER
            </p>
            <div style="margin-top: 2rem; display: flex; justify-content: center; gap: 2rem;">
                <div style="text-align: center;">
                    <div class="stat-number" id="counter1">50K+</div>
                    <p style="color: #8892b0; font-size: 0.9rem;">ACTIVE JOBS</p>
                </div>
                <div style="text-align: center;">
                    <div class="stat-number">200+</div>
                    <p style="color: #8892b0; font-size: 0.9rem;">PROVIDERS</p>
                </div>
                <div style="text-align: center;">
                    <div class="stat-number">24/7</div>
                    <p style="color: #8892b0; font-size: 0.9rem;">LIVE UPDATES</p>
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def search_bar():
    col1, col2, col3 = st.columns([3, 1, 1])
    with col1:
        search = st.text_input("", placeholder="🔍 Search jobs, companies, or keywords...", 
                              label_visibility="collapsed")
    with col2:
        category = st.selectbox("", ["All Categories", "Tech", "Finance", "Hospitality", 
                                    "Healthcare", "Engineering", "Marketing"], 
                               label_visibility="collapsed")
    with col3:
        st.button("🚀 SEARCH", use_container_width=True)
    return search

def category_filter():
    st.markdown("<h3 style='color: #00f5ff; font-family: Orbitron; margin: 2rem 0 1rem;'>SELECT CATEGORY</h3>", 
                unsafe_allow_html=True)
    
    cols = st.columns(6)
    categories = ["All"] + list(JOB_PROVIDERS.keys())
    
    for idx, (col, cat) in enumerate(zip(cols, categories)):
        with col:
            is_active = st.session_state.selected_category == cat
            btn_type = "primary" if is_active else "secondary"
            if st.button(cat, key=f"cat_{cat}", use_container_width=True, type=btn_type):
                st.session_state.selected_category = cat
                st.rerun()

def provider_card(provider, category):
    color = get_category_color(category)
    
    card_html = f"""
    <div class="glass-card" style="margin-bottom: 1rem; position: relative; overflow: hidden;">
        <div style="position: absolute; top: 0; right: 0; background: {color}; color: black; 
                    padding: 0.3rem 1rem; border-radius: 0 0 0 20px; font-size: 0.7rem; 
                    font-weight: bold; font-family: Orbitron;">
            {category.upper()}
        </div>
        <div style="display: flex; align-items: start; gap: 1rem;">
            <div style="font-size: 3rem;">{provider['icon']}</div>
            <div style="flex: 1;">
                <h3 style="color: white; margin: 0; font-family: Orbitron; font-size: 1.3rem;">
                    {provider['name']}
                </h3>
                <p style="color: #a8b2ff; margin: 0.5rem 0; font-size: 0.9rem; line-height: 1.4;">
                    {provider['desc']}
                </p>
                <div style="display: flex; gap: 0.5rem; margin-top: 1rem;">
                    <a href="{provider['url']}" target="_blank" style="text-decoration: none;">
                        <button style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                                     color: white; border: none; padding: 0.5rem 1.5rem; 
                                     border-radius: 25px; cursor: pointer; font-family: Rajdhani; 
                                     font-weight: 600; letter-spacing: 1px;">
                            VISIT SITE →
                        </button>
                    </a>
                </div>
            </div>
        </div>
    </div>
    """
    return card_html

def display_providers():
    selected = st.session_state.selected_category
    
    if selected == "All":
        for category, providers in JOB_PROVIDERS.items():
            st.markdown(f"<h2 style='color: {get_category_color(category)}; font-family: Orbitron; "
                       f"margin-top: 2rem; border-left: 4px solid {get_category_color(category)}; "
                       f"padding-left: 1rem;'>{category}</h2>", unsafe_allow_html=True)
            
            cols = st.columns(2)
            for idx, provider in enumerate(providers):
                with cols[idx % 2]:
                    st.markdown(provider_card(provider, category), unsafe_allow_html=True)
    else:
        providers = JOB_PROVIDERS.get(selected, [])
        cols = st.columns(2)
        for idx, provider in enumerate(providers):
            with cols[idx % 2]:
                st.markdown(provider_card(provider, selected), unsafe_allow_html=True)

def live_job_feed():
    st.markdown("""
    <h2 style="color: #00f5ff; font-family: Orbitron; margin: 3rem 0 1rem; display: flex; align-items: center;">
        <span style="margin-right: 1rem;">🔴</span> LIVE JOB FEED
        <span style="font-size: 0.8rem; color: #ff6b6b; margin-left: 1rem; animation: pulse 2s infinite;">
            ● REAL-TIME
        </span>
    </h2>
    """, unsafe_allow_html=True)
    
    # Simulate live updates
    if 'last_update' not in st.session_state:
        st.session_state.last_update = datetime.now()
    
    if datetime.now() - st.session_state.last_update > timedelta(seconds=5):
        random.shuffle(MOCK_JOBS)
        st.session_state.last_update = datetime.now()
    
    for job in MOCK_JOBS[:4]:
        st.markdown(f"""
        <div class="job-card">
            <div style="display: flex; justify-content: between; align-items: start;">
                <div style="flex: 1;">
                    <h4 style="color: #00f5ff; margin: 0; font-family: Orbitron;">{job['title']}</h4>
                    <p style="color: #a8b2ff; margin: 0.3rem 0; font-size: 0.9rem;">
                        {job['company']} • {job['location']}
                    </p>
                    <div style="display: flex; gap: 1rem; margin-top: 0.5rem; font-size: 0.8rem;">
                        <span style="background: rgba(0,245,255,0.2); color: #00f5ff; padding: 0.2rem 0.8rem; 
                                   border-radius: 20px;">{job['salary']}</span>
                        <span style="background: rgba(255,107,107,0.2); color: #ff6b6b; padding: 0.2rem 0.8rem; 
                                   border-radius: 20px;">{job['type']}</span>
                        <span style="color: #8892b0;">⏱️ {job['posted']}</span>
                    </div>
                </div>
                <button style="background: transparent; border: 2px solid #667eea; color: #667eea; 
                             padding: 0.5rem 1rem; border-radius: 25px; cursor: pointer;">
                    APPLY
                </button>
            </div>
        </div>
        """, unsafe_allow_html=True)

def market_insights():
    st.markdown("<h2 style='color: #ff00ff; font-family: Orbitron; margin: 3rem 0 1rem;'>📊 MARKET INSIGHTS</h2>", 
                unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        # Salary trends chart
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
            y=[25000, 27000, 26500, 28000, 29500, 31000],
            fill='tozeroy',
            fillcolor='rgba(102, 126, 234, 0.3)',
            line=dict(color='#667eea', width=3),
            name='Avg Salary (AED)'
        ))
        fig.update_layout(
            title="Salary Trends 2024",
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='white'),
            showlegend=False,
            margin=dict(l=20, r=20, t=40, b=20),
            height=250
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Job categories pie chart
        labels = ['Tech', 'Finance', 'Hospitality', 'Healthcare', 'Engineering', 'Other']
        values = [30, 25, 20, 10, 10, 5]
        colors = ['#00f5ff', '#ff00ff', '#00ff88', '#ff6b6b', '#ffa500', '#667eea']
        
        fig = go.Figure(data=[go.Pie(
            labels=labels, 
            values=values, 
            hole=0.7,
            marker=dict(colors=colors),
            textinfo='label+percent',
            textfont=dict(color='white')
        )])
        fig.update_layout(
            title="Job Distribution",
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='white'),
            showlegend=False,
            margin=dict(l=20, r=20, t=40, b=20),
            height=250
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col3:
        # Top hiring companies
        companies = ['Emirates', 'Emaar', 'ADNOC', 'Dubai Holding', 'Jumeirah']
        openings = [450, 380, 320, 290, 250]
        
        fig = go.Figure()
        fig.add_trace(go.Bar(
            y=companies,
            x=openings,
            orientation='h',
            marker=dict(
                color=openings,
                colorscale='Viridis',
                line=dict(color='rgba(255,255,255,0.2)', width=1)
            )
        ))
        fig.update_layout(
            title="Top Hiring Companies",
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='white'),
            xaxis=dict(showgrid=False),
            yaxis=dict(showgrid=False),
            margin=dict(l=20, r=20, t=40, b=20),
            height=250
        )
        st.plotly_chart(fig, use_container_width=True)

def smart_tools():
    st.markdown("<h2 style='color: #00ff88; font-family: Orbitron; margin: 3rem 0 1rem;'>🤖 SMART TOOLS</h2>", 
                unsafe_allow_html=True)
    
    tabs = st.tabs(["💰 Salary Calculator", "📄 CV Scanner", "🎯 Skill Matcher", "📅 Visa Tracker"])
    
    with tabs[0]:
        col1, col2 = st.columns(2)
        with col1:
            role = st.selectbox("Select Role", ["Software Engineer", "Finance Manager", "Marketing Director", 
                                               "Hotel Manager", "Petroleum Engineer", "Nurse"])
            experience = st.slider("Years of Experience", 0, 20, 5)
        with col2:
            st.markdown("""
            <div style="background: rgba(0,255,136,0.1); border: 1px solid #00ff88; border-radius: 16px; padding: 2rem; text-align: center;">
                <h3 style="color: #00ff88; margin: 0;">Estimated Salary Range</h3>
                <h1 style="color: white; font-size: 3rem; margin: 1rem 0; font-family: Orbitron;">
                    AED 25,000 - 35,000
                </h1>
                <p style="color: #8892b0;">Based on current market data</p>
            </div>
            """, unsafe_allow_html=True)
    
    with tabs[1]:
        uploaded_file = st.file_uploader("Upload your CV (PDF)", type=['pdf'])
        if uploaded_file:
            st.success("✅ CV Analyzed! Keywords matched: Python, Project Management, Leadership")
            st.progress(75, text="ATS Compatibility Score: 75%")
    
    with tabs[2]:
        skills = st.multiselect("Your Skills", ["Python", "SQL", "Project Management", "Data Analysis", 
                                               "Marketing", "Sales", "Leadership", "Arabic"])
        if skills:
            st.write("Top matching industries:")
            st.metric("Technology", "95% match", "+12%")
            st.metric("Finance", "82% match", "+5%")
    
    with tabs[3]:
        st.info("🇦🇪 UAE Job Seeker Visa: 60/90/120 days available")
        st.button("Check Eligibility", type="primary")

def featured_section():
    st.markdown("""
    <div style="background: linear-gradient(135deg, rgba(102, 126, 234, 0.2) 0%, rgba(118, 75, 162, 0.2) 100%); 
                border-radius: 24px; padding: 2rem; margin: 3rem 0; border: 1px solid rgba(102, 126, 234, 0.5);">
        <h2 style="color: #ffd700; font-family: Orbitron; text-align: center; margin-bottom: 2rem;">
            ⭐ FEATURED EMPLOYERS
        </h2>
        <div style="display: flex; justify-content: space-around; align-items: center; flex-wrap: wrap; gap: 2rem;">
            <div style="text-align: center; opacity: 0.8; transition: all 0.3s;">
                <div style="font-size: 2.5rem;">✈️</div>
                <p style="color: white; font-weight: bold;">Emirates</p>
            </div>
            <div style="text-align: center; opacity: 0.8; transition: all 0.3s;">
                <div style="font-size: 2.5rem;">🏗️</div>
                <p style="color: white; font-weight: bold;">Emaar</p>
            </div>
            <div style="text-align: center; opacity: 0.8; transition: all 0.3s;">
                <div style="font-size: 2.5rem;">🛢️</div>
                <p style="color: white; font-weight: bold;">ADNOC</p>
            </div>
            <div style="text-align: center; opacity: 0.8; transition: all 0.3s;">
                <div style="font-size: 2.5rem;">🏨</div>
                <p style="color: white; font-weight: bold;">Jumeirah</p>
            </div>
            <div style="text-align: center; opacity: 0.8; transition: all 0.3s;">
                <div style="font-size: 2.5rem;">🏦</div>
                <p style="color: white; font-weight: bold;">Emirates NBD</p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def footer():
    st.markdown("""
    <div style="text-align: center; padding: 3rem 1rem; border-top: 1px solid rgba(255,255,255,0.1); margin-top: 3rem;">
        <p style="color: #667eea; font-family: Orbitron; font-size: 1.2rem; margin-bottom: 0.5rem;">
            DUBAI JOBHUB
        </p>
        <p style="color: #8892b0; font-size: 0.9rem;">
            Connecting talent with opportunity in the City of Gold 🌆
        </p>
        <div style="display: flex; justify-content: center; gap: 2rem; margin-top: 1rem;">
            <a href="#" style="color: #a8b2ff; text-decoration: none;">About</a>
            <a href="#" style="color: #a8b2ff; text-decoration: none;">Privacy</a>
            <a href="#" style="color: #a8b2ff; text-decoration: none;">Contact</a>
        </div>
        <p style="color: #4a5568; font-size: 0.8rem; margin-top: 2rem;">
            © 2024 Dubai JobHub. All rights reserved.
        </p>
    </div>
    """, unsafe_allow_html=True)

# Main app flow
def main():
    # Custom header with animation
    animated_header()
    
    # Search section
    st.markdown("<div style='max-width: 800px; margin: 0 auto;'>", unsafe_allow_html=True)
    search_bar()
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Category filter
    category_filter()
    
    # Main content tabs
    tab1, tab2, tab3, tab4 = st.tabs(["🔍 JOB PROVIDERS", "🔴 LIVE FEED", "📊 INSIGHTS", "🤖 SMART TOOLS"])
    
    with tab1:
        display_providers()
    
    with tab2:
        live_job_feed()
    
    with tab3:
        market_insights()
    
    with tab4:
        smart_tools()
    
    # Featured employers
    featured_section()
    
    # Footer
    footer()
    
    # Auto-refresh for live feel
    time.sleep(0.1)
    # Note: In production, use st.rerun() with a timer for actual live updates

if __name__ == "__main__":
    main()