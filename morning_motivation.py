import streamlit as st
import random

st.set_page_config(page_title="Morning Motivation", page_icon="🔥", layout="centered")

st.title("🔥 MORNING DOMINANCE GENERATOR")
st.caption("Start your day with strength, clarity, and ruthless purpose.")

# --- Powerful motivation lines ---
MOTIVATION_LINES = [
    "Stop negotiating with your weakness. Today you move with purpose.",
    "You already know what to do. Now do it without hesitation.",
    "Discipline is the difference between who you are and who you want to be.",
    "Your comfort zone is a coffin. Get out and conquer the day.",
    "No excuses. No waiting. No fear. Attack the day.",
    "Victory belongs to the man who decides he deserves more than average.",
    "You are not here to survive the day — you are here to dominate it.",
    "Your goals don’t care how you feel. Show up anyway.",
    "Strength is built in silence. Work now, celebrate later.",
    "Most men drift through life. You choose to drive through it.",
    "You’re 10 times more capable than you allow yourself to believe.",
    "Nobody is coming to save you — and that is your greatest power.",
    "The man you fear becoming is the man you're becoming if you stay passive.",
]

# --- Deeper philosophical dominance statements ---
DEEP_LINES = [
    "Your life becomes meaningful the moment you take responsibility for every part of it.",
    "Clarity comes from action, not thinking. Move.",
    "You don’t rise to the level of your goals; you fall to the level of your discipline.",
    "Your suffering is the forge where your future self is created.",
    "The world respects results, not intentions.",
    "Strength is built by deliberately choosing the harder path.",
]

# --- Daily challenge ---
CHALLENGES = [
    "Do 50 push-ups before the day ends.",
    "Walk for 45 minutes with no music — face your thoughts.",
    "Write down the top 3 things you MUST win today.",
    "Clean your room or workspace to reset your mind.",
    "Send one message to someone who elevates you.",
    "Avoid junk food completely today — command your impulses.",
]


# --- Generate motivation ---
def generate_message():
    line1 = random.choice(MOTIVATION_LINES)
    line2 = random.choice(DEEP_LINES)
    challenge = random.choice(CHALLENGES)

    return (
        f"### 🔥 Morning Charge\n"
        f"**{line1}**\n\n"
        f"### 🧠 Inner Discipline\n"
        f"_{line2}_\n\n"
        f"### ⚔️ Daily Challenge\n"
        f"**{challenge}**"
    )

# --- UI ---
if st.button("Generate Today's Motivation ⚡"):
    st.markdown(generate_message())
else:
    st.info("Press the button to receive your morning charge.")



