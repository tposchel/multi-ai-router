import streamlit as st
import asyncio
import os
from dotenv import load_dotenv

from router import SharedContext, MultiAIRouter
from router.providers.anthropic import AnthropicProvider
from router.providers.xai import XAIProvider

load_dotenv()

st.set_page_config(page_title="Multi-AI Router", layout="wide")
st.title("Multi-AI Router — April 2026")

router = MultiAIRouter()
router.register_provider("anthropic", AnthropicProvider())
router.register_provider("xai", XAIProvider())

available = []
if os.getenv("ANTHROPIC_API_KEY"):
    available.append("anthropic")
if os.getenv("GROK_API_KEY"):
    available.append("xai")

if not available:
    st.error("No API keys found. Please set ANTHROPIC_API_KEY or GROK_API_KEY")
    st.stop()

query = st.text_area("Query", height=140)

if st.button("Route"):
    if query:
        with st.spinner("Routing..."):
            detected_task = router.detect_task_type(query)
            ctx = SharedContext(session_id="ui")
            response, _, matched_rule, confidence = asyncio.run(
                router.route(ctx, query, task_type=detected_task)
            )
            st.write(response)

            with st.expander("Routing Decision"):
                st.write(f"Task: {detected_task}")
                st.write(f"Rule: {matched_rule.get('id')}")
                st.write(f"Provider: {matched_rule.get('route_to')}")
                st.write(f"Model: {matched_rule.get('model')}")
                st.metric("Confidence", f"{confidence:.0%}")

            # FinOps section
            with st.expander("FinOps & Cost Tracking"):
                summary = router.finops.get_spend_summary()
                st.metric("Total Spend (USD)", f"${summary['total_spend']:.4f}")
                st.metric("Total Calls", summary["calls"])
                st.info("Costs logged to finops/spend.jsonl for analysis.")