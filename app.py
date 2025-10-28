import streamlit as st
import random
import time

st.set_page_config(page_title="Simple Car Game", layout="centered")

# Initialize session state
if "car_x" not in st.session_state:
    st.session_state.car_x = 3
if "obstacle_x" not in st.session_state:
    st.session_state.obstacle_x = random.randint(1, 5)
if "obstacle_y" not in st.session_state:
    st.session_state.obstacle_y = 0
if "score" not in st.session_state:
    st.session_state.score = 0
if "game_over" not in st.session_state:
    st.session_state.game_over = False

# Game layout
road_width = 5

def draw_game():
    grid = [["⬛"] * road_width for _ in range(6)]

    if 0 <= st.session_state.obstacle_y < 6:
        grid[st.session_state.obstacle_y][st.session_state.obstacle_x - 1] = "🚧"

    grid[5][st.session_state.car_x - 1] = "🚗"

    for row in grid:
        st.write("".join(row))

# Controls
col1, col2, col3 = st.columns(3)
with col1:
    if st.button("⬅️ Left") and st.session_state.car_x > 1:
        st.session_state.car_x -= 1
with col2:
    if st.button("Restart 🔁"):
        for key in ["car_x", "obstacle_x", "obstacle_y", "score", "game_over"]:
            del st.session_state[key]
        st.rerun()
with col3:
    if st.button("➡️ Right") and st.session_state.car_x < road_width:
        st.session_state.car_x += 1

st.subheader(f"Score: {st.session_state.score}")

# Game loop (simple tick)
if not st.session_state.game_over:
    st.session_state.obstacle_y += 1
    if st.session_state.obstacle_y > 5:
        st.session_state.obstacle_y = 0
        st.session_state.obstacle_x = random.randint(1, road_width)
        st.session_state.score += 1

    if st.session_state.obstacle_y == 5 and st.session_state.obstacle_x == st.session_state.car_x:
        st.session_state.game_over = True
        st.error("💥 Crash! Game Over 💥")

draw_game()
time.sleep(0.3)
st.rerun()
