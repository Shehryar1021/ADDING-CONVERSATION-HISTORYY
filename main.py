from groq import generate_response
import io
import streamlit as st
CSS = """
 <style>
 .history-wrap{max-height:420px;overflow-y:auto;padding-right:6px;}
 .qa-card{
  border:1px solid #e6e6e6;
  background: #ffffff;
  border-radius: 10px;
  padding: 14px 16px;
  margin: 10px 0;
  box-shadow: 0 1px 2px rgba(0,0,0,0.04);
  }
  .q{font-weight:700;color:#0a6ebd; margin-bottom:8px;}
   .a{white-space: pre-wrap;color:#333;line-height:1.5;}
   </style>"""
def export_bytes(history):
  text = "".join([f"Q{i}: {h['question']}\nA{i}: {h['answer']}\n\n" for i, h in enumerate(history,1)])
  return io.BytesIO(text.encode("utf-8"))
def setup_ui():
  st.set_page_config(page_title="AI TEACHING ASSISTANT",layout="centered")
  st.title("AI TEACHING ASSISTANT")
  st.write("ASK ME ANYTHING ABOUT VARIOUS SUBJECTS, AND ILL PROVIDE AN INSIGHTFUL ANSWER.")
  st.session_state.setdefault("history", [])
  col_clear, col_export = st.columns([1,2])
  with col_clear:
    if st.button("CLEAR CONVERSATION"):
      st.session_state.history = []
      st.rerun()
  with col_export:
    if st.session_state.history:
      st.download_button(
        label = "EXPORT CHAT HISTORY",
        data = export_bytes(st.session_state.history),
        file_name = "AI_TEACHING_ASSISTANT_CONVERSATION.txt",
        mime= "text/plain")