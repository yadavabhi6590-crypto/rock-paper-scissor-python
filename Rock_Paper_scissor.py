# """
# Workfloe of project
# 1-input  from user(Rock, paper,scissor)
# 2- Computer choice(Computer will choose Randomly not conditionally)
# 3- Result print

# Logic
# CASES:
# A-Rock
# Rock-Rock=tie
# Rock-Paper=paper win
# Rock-scissor=Rock Wine

# B- Paper

# Paper-paper =tie
# Paper-Rock=Paper win
# Paper- Scissor= Scissor Win

# C-Scissor

# Scissor-scissor= tie
# Scissor-Rock=rock win
# Scissor-Paper= scissor win

# """


# import random
# item_list=["Rock","Paper","Scissor"]

# user_choice=input("Enter your move =Rock ,Paper,Scissor=").strip()
# comp_choice=random.choice(item_list)

# print(f"\nUser choice = {user_choice},\nComputer Choice ={comp_choice}\n")


# if user_choice == comp_choice:
#     print("Both chooses same = Match tie")
# elif user_choice == "Rock":
#     if comp_choice=="Paper":
#         print("Paper cover Rock - Computer win")
#     else:
#         print("Rock Smashes Scissor = You win! ")

# elif user_choice=="Paper":
#     if comp_choice == "Scissor":
#         print("Scissore cuts paper - Computer win")
#     else:
#         print("Paper cover rock, You win ")
# elif user_choice=="Scissor":
#     if comp_choice =="Paper":
#         print("Scissor Cuts paper , you Win")
#     else:
#         print("Rock Smashes scissor, Computer win ")
# else:
#     print("Invalid Input ! Please enter Rock, Paper, or scissor")


"""
Rock, Paper, Scissor — Streamlit UI version
Run with: streamlit run rps_streamlit_app.py
"""

import streamlit as st
import random

st.set_page_config(page_title="Rock Paper Scissor", page_icon="🎮", layout="centered")

CHOICES = ["Rock", "Paper", "Scissor"]
EMOJI = {"Rock": "🪨", "Paper": "📄", "Scissor": "✂️"}
BEATS = {"Rock": "Scissor", "Paper": "Rock", "Scissor": "Paper"}  # key beats value

# --- Session state for score tracking ---
if "wins" not in st.session_state:
    st.session_state.wins = 0
    st.session_state.losses = 0
    st.session_state.ties = 0

st.title("🎮 Rock · Paper · Scissor")
st.caption("Pick a move. The computer picks randomly. Let's see who wins!")

col1, col2, col3 = st.columns(3)
user_choice = None
if col1.button(f"{EMOJI['Rock']}  Rock", use_container_width=True):
    user_choice = "Rock"
if col2.button(f"{EMOJI['Paper']}  Paper", use_container_width=True):
    user_choice = "Paper"
if col3.button(f"{EMOJI['Scissor']}  Scissor", use_container_width=True):
    user_choice = "Scissor"


def decide(user, comp):
    if user == comp:
        return "tie", "🤝 Both chose the same — it's a tie!"
    if BEATS[user] == comp:
        return "win", f"🎉 {user} beats {comp} — You win!"
    return "loss", f"💻 {comp} beats {user} — Computer wins!"


if user_choice:
    comp_choice = random.choice(CHOICES)
    result, message = decide(user_choice, comp_choice)

    st.divider()
    c1, c2 = st.columns(2)
    c1.metric("Your move", f"{EMOJI[user_choice]} {user_choice}")
    c2.metric("Computer's move", f"{EMOJI[comp_choice]} {comp_choice}")

    if result == "win":
        st.success(message)
        st.session_state.wins += 1
        st.balloons()
    elif result == "loss":
        st.error(message)
        st.session_state.losses += 1
    else:
        st.info(message)
        st.session_state.ties += 1

st.divider()
s1, s2, s3 = st.columns(3)
s1.metric("Wins", st.session_state.wins)
s2.metric("Losses", st.session_state.losses)
s3.metric("Ties", st.session_state.ties)

if st.button("🔄 Reset Score"):
    st.session_state.wins = 0
    st.session_state.losses = 0
    st.session_state.ties = 0
    st.rerun()