import streamlit as st
import time
import random

from ai_logic import (
    GOAL_STATE, h1_misplaced_tiles, h2_manhattan_distance, 
    solve_puzzle_a_star, generate_random_state, 
    is_adjacent_to_blank, swap_with_blank, get_neighbors
)
from ui_components import load_css, draw_bar_chart

st.set_page_config(page_title="8-Puzzle AI Solver", page_icon="🧩", layout="wide")
load_css()

# Session State
if 'board' not in st.session_state: st.session_state.board = (1, 2, 3, 4, 0, 5, 7, 8, 6) 
if 'moves' not in st.session_state: st.session_state.moves = 0
if 'ai_solving' not in st.session_state: st.session_state.ai_solving = False
if 'solution_moves' not in st.session_state: st.session_state.solution_moves = 0

# Header
st.title("🧩 8-Puzzle AI Solver")
st.markdown("<p style='text-align: center; color: #9CA3AF;'>Click a tile adjacent to the blank space to move it.</p>", unsafe_allow_html=True)

# Moves Count
st.markdown(f"<div style='text-align: center; margin-bottom: 20px;'><span style='background-color: #1E293B; padding: 8px 20px; border-radius: 20px; color: #00FFFF; border: 1px solid #00FFFF;'>Total Moves: {st.session_state.moves}</span></div>", unsafe_allow_html=True)

# Game Board
board = st.session_state.board
# Center the board using columns
col1, col2, col3 = st.columns([1, 1.5, 1]) 
with col2:
    # We wrap the board in a styled container
    st.markdown('<div class="board-container">', unsafe_allow_html=True)
    for i in range(3):
        cols = st.columns(3)
        for j in range(3):
            idx = i * 3 + j
            val = board[idx]
            with cols[j]:
                if val == 0:
                    st.button(" ", key=f"btn_{idx}", disabled=True)
                else:
                    if st.button(f"{val}", key=f"btn_{idx}"):
                        if is_adjacent_to_blank(board, idx) and not st.session_state.ai_solving:
                            st.session_state.board = swap_with_blank(board, idx)
                            st.session_state.moves += 1
                            st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Controls
c1, c2, c3, c4, c5 = st.columns(5)
with c1:
    if st.button("✨ New Game"):
        st.session_state.board = generate_random_state()
        st.session_state.moves = 0
        st.session_state.ai_solving = False
        st.rerun()
with c2:
    if st.button("🔄 Reset"):
        st.session_state.board = (1, 2, 3, 4, 0, 5, 7, 8, 6)
        st.session_state.moves = 0
        st.session_state.ai_solving = False
        st.rerun()
with c3:
    if st.button("🔀 Shuffle"):
        b = st.session_state.board
        for _ in range(25):
            b, _ = random.choice(get_neighbors(b))
        st.session_state.board = b
        st.session_state.moves = 0
        st.rerun()
with c4:
    if st.button("💡 Get Hint"):
        sol, _, _ = solve_puzzle_a_star(st.session_state.board, h2_manhattan_distance)
        if sol:
            st.info(f"💡 Hint: Move the blank tile **{sol[0]}**")
with c5:
    if st.button("⚡ Solve with A*"):
        st.session_state.ai_solving = True
        sol, nodes, t_time = solve_puzzle_a_star(st.session_state.board, h2_manhattan_distance)
        
        if sol:
            st.session_state.solution_moves = len(sol)
            anim = st.empty()
            curr_b = st.session_state.board
            
            for move in sol:
                z = curr_b.index(0)
                r, c = z // 3, z % 3
                mm = {"Up": (-1, 0), "Down": (1, 0), "Left": (0, -1), "Right": (0, 1)}
                dr, dc = mm[move]
                ni = (r + dr) * 3 + (c + dc)
                
                bl = list(curr_b)
                bl[z], bl[ni] = bl[ni], bl[z]
                curr_b = tuple(bl)
                st.session_state.moves += 1
                
                with anim.container():
                    cl, cc, cr = st.columns([1, 1.5, 1])
                    with cc:
                        st.markdown('<div class="board-container">', unsafe_allow_html=True)
                        for i in range(3):
                            cols = st.columns(3)
                            for j in range(3):
                                idx = i * 3 + j
                                val = curr_b[idx]
                                with cols[j]:
                                    if val == 0: 
                                        st.markdown('<div style="height:85px;width:85px;border:2px dashed #374151;border-radius:12px;margin:0 auto;"></div>', unsafe_allow_html=True)
                                    else: 
                                        st.markdown(f'<div style="height:85px;width:85px;display:flex;align-items:center;justify-content:center;font-size:32px;font-weight:900;border-radius:12px;background:linear-gradient(145deg,#0F172A,#1E293B);color:#00FFFF;border:2px solid #164E63;margin:0 auto;">{val}</div>', unsafe_allow_html=True)
                        st.markdown('</div>', unsafe_allow_html=True)
                time.sleep(0.3)
                
            st.session_state.board = curr_b
            st.session_state.ai_solving = False
            st.success(f"🎉 Puzzle Solved in exactly **{len(sol)} moves**!")
            time.sleep(1)
            st.rerun()

# Live Evaluation
st.markdown("<br><hr style='border-color: #1E293B;'>", unsafe_allow_html=True)
c_h = h2_manhattan_distance(st.session_state.board)
c_g = st.session_state.moves
c_f = c_g + c_h

st.markdown("<p style='color: #FF007F; font-size: 14px; letter-spacing: 2px; text-align:center;'>⚙️ LIVE EVALUATION FUNCTION</p>", unsafe_allow_html=True)
st.markdown(f"<h2 style='text-align: center; color: white;'>f(n) = <span style='color: #00FFFF;'>g(n)</span> + <span style='color: #FF007F;'>h(n)</span></h2>", unsafe_allow_html=True)

m1, m2, m3 = st.columns(3)
m1.metric("G(N) - Cost", c_g)
m2.metric("H(N) - Heuristic", c_h)
m3.metric("F(N) - Total", c_f)

fig = draw_bar_chart(c_g, c_h, c_f)
st.pyplot(fig)
