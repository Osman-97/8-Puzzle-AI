import streamlit as st
import matplotlib.pyplot as plt

def load_css():
    custom_css = """
    <style>
        /* Main Container */
        .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
            max-width: 1000px;
        }
        
        .stApp { 
            background: linear-gradient(135deg, #090A0F 0%, #111827 100%); 
            color: #E2E8F0; 
            font-family: 'Segoe UI', sans-serif; 
        }
        
        /* Global Headers */
        h1 { color: #00FFFF !important; text-align: center; text-shadow: 0px 0px 15px rgba(0, 255, 255, 0.6); font-family: 'Courier New', monospace; }
        h2 { color: #FFD700 !important; text-align: center; font-size: 24px !important; }
        
        /* Game Board Container Styling */
        .board-container {
            background-color: #0F172A;
            border: 2px solid #1E293B;
            border-radius: 20px;
            padding: 20px;
            box-shadow: 0px 0px 30px rgba(0, 255, 255, 0.1);
            margin: 0 auto;
            width: fit-content;
        }

        /* Tiles Styling */
        div[data-testid="stHorizontalBlock"] div[data-testid="stButton"] > button {
            height: 85px !important; 
            width: 85px !important; 
            font-size: 32px !important; 
            font-weight: 900; 
            border-radius: 12px;
            background: linear-gradient(145deg, #0F172A, #1E293B); 
            color: #00FFFF !important; 
            border: 2px solid #164E63;
            box-shadow: 3px 3px 10px rgba(0,0,0,0.5), inset 0 0 10px rgba(0, 255, 255, 0.1);
            transition: all 0.2s ease; 
            margin: 0 auto !important; 
            display: flex; 
            align-items: center; 
            justify-content: center;
            padding: 0 !important;
        }
        
        div[data-testid="stHorizontalBlock"] div[data-testid="stButton"] > button:hover {
            border-color: #00FFFF; 
            box-shadow: 0px 0px 20px rgba(0, 255, 255, 0.7); 
            transform: translateY(-2px) scale(1.02);
        }
        
        div[data-testid="stHorizontalBlock"] div[data-testid="stButton"] > button:disabled {
            background-color: transparent !important; 
            border: 2px dashed #374151 !important; 
            color: transparent !important; 
            box-shadow: none !important;
        }
        
        /* Control Buttons Styling (Chote aur clean) */
        .stButton > button {
            background-color: #1E293B;
            color: #E2E8F0;
            border: 1px solid #334155;
            border-radius: 8px;
            padding: 0.4rem 1rem;
            font-weight: 600;
            transition: all 0.2s;
            width: auto !important;
        }
        .stButton > button:hover {
            border-color: #00FFFF;
            color: #00FFFF;
        }
        
        /* Special Solve Button (Pink) */
        div[data-testid="column"]:nth-child(6) > div > button {
            background: linear-gradient(45deg, #FF007F, #FF0055) !important; 
            color: white !important; 
            border: none !important; 
            box-shadow: 0 4px 15px rgba(255, 0, 127, 0.4);
        }
        
        div[data-testid="metric-container"] { 
            background-color: #1E293B; 
            border: 1px solid #334155; 
            padding: 10px; 
            border-radius: 10px; 
        }
        #MainMenu {visibility: hidden;} footer {visibility: hidden;}
    </style>
    """
    st.markdown(custom_css, unsafe_allow_html=True)

def draw_bar_chart(g, h, f):
    fig, ax = plt.subplots(figsize=(6, 1.5))
    fig.patch.set_facecolor('#0B0F19')
    ax.set_facecolor('#0B0F19')
    
    bars = ax.barh(['g(n)', 'h(n)', 'f(n)'], [g, h, f], color=['#00FFFF', '#FF007F', '#FFD700'], height=0.5)
    
    ax.spines['bottom'].set_color('#334155')
    ax.spines['left'].set_color('#334155')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    
    ax.tick_params(axis='x', colors='#9CA3AF')
    ax.tick_params(axis='y', colors='#E2E8F0', labelsize=12)
    
    for bar in bars:
        width = bar.get_width()
        ax.text(width + 0.1, bar.get_y() + bar.get_height()/2, f'{width}', ha='left', va='center', color='white', fontweight='bold')
        
    plt.tight_layout()
    return fig