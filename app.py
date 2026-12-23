"""Streamlit UI for the AI Shopping Agent."""

import streamlit as st

from agent import run_agent_turn
from db import DB_PATH
from seed import seed_database
from tools import cancel_order, confirm_order, prepare_order

if not DB_PATH.exists():
    seed_database()

TRY_ASKING = [
    "Find me organic honey under $20 with 4.5+ rating",
    "What are the best rated coffees?",
    "Show me organic snacks under $10",
    "Which cooking oils have a rating above 4.5?",
    "What do reviewers say about the Manuka honey?",
    "Cheapest dairy-free milk alternatives",
]

st.set_page_config(
    page_title="AI Shopping Agent",
    page_icon="🛒",
    layout="centered",
    initial_sidebar_state="auto",
)


def _render_pending_order() -> None:
    """Render the pending demo order card with Confirm and Cancel buttons."""
    order = st.session_state.pending_order
    if not order:
        return

    with st.container(border=True):
        st.markdown("**Demo order**")
        st.write(
            f"**Item:** {order['product_name']}  \n"
            f"**Quantity:** {order['quantity']}  \n"
            f"**Total:** ${order['total']:.2f}"
        )
        col1, col2 = st.columns(2)
        with col1:
            if st.button("Confirm", type="primary", use_container_width=True):
                res = confirm_order(order["order_id"])
                if "error" in res:
                    st.error(res["error"])
                else:
                    st.session_state.pending_order = None
                    st.session_state.messages.append(
                        {
                            "role": "assistant",
                            "content": f"✅ Demo order **#{res['order_id']}** confirmed!",
                            "products": [],
                        }
                    )
                    st.rerun()
        with col2:
            if st.button("Cancel", use_container_width=True):
                res = cancel_order(order["order_id"])
                if "error" in res:
                    st.error(res["error"])
                else:
                    st.session_state.pending_order = None
                    st.session_state.messages.append(
                        {
                            "role": "assistant",
                            "content": f"❌ Demo order **#{res['order_id']}** cancelled.",
                            "products": [],
                        }
                    )
                    st.rerun()


def _init_state() -> None:
    """Initialize Streamlit session state keys."""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "history" not in st.session_state:
        st.session_state.history = []
    if "last_products" not in st.session_state:
        st.session_state.last_products = []
    if "pending_order" not in st.session_state:
        st.session_state.pending_order = None


def _reset_chat() -> None:
    """Clear conversation history, last results, and pending order."""
    st.session_state.messages = []
    st.session_state.history = []
    st.session_state.last_products = []
    st.session_state.pending_order = None


def _handle_prompt(prompt: str) -> None:
    """Send a user prompt to the agent and store the response safely."""
    st.session_state.messages.append({"role": "user", "content": prompt})

    try:
        with st.spinner("Searching..."):
            reply, history, last_products, pending_order = run_agent_turn(
                prompt,
                st.session_state.history,
                st.session_state.last_products,
                st.session_state.pending_order,
                verbose=False,
            )
        st.session_state.history = history
        st.session_state.last_products = last_products
        st.session_state.pending_order = pending_order
        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": reply,
                "products": list(last_products),
            }
        )
    except Exception as exc:
        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": f"⚠️ Sorry, I couldn't process that right now: {exc}",
                "products": [],
            }
        )


def _render_product_cards(products: list[dict], msg_idx: int) -> None:
    """Render numbered product cards with an Order button."""
    for idx, prod in enumerate(products, start=1):
        tags = []
        if prod.get("is_organic"):
            tags.append("Organic")
        if prod.get("is_dairy_free"):
            tags.append("Dairy-Free")
        tag_str = " · ".join(tags) if tags else "Standard"

        with st.container(border=True):
            st.markdown(f"**{idx}. {prod['name']}**")
            st.caption(
                f"${prod['price']:.2f}  |  Rating: {prod['rating']}  |  {tag_str}"
            )
            if st.button(
                "Order",
                key=f"order_{msg_idx}_{prod['id']}_{idx}",
                use_container_width=True,
            ):
                order = prepare_order(prod["id"], quantity=1)
                if "order_id" in order:
                    st.session_state.pending_order = order
                    st.toast(f"Demo order prepared for {prod['name']} (pending).")


def _render_pending_order() -> None:
    """Render the pending demo order card with Confirm and Cancel buttons."""
    order = st.session_state.pending_order
    if not order:
        return

    with st.container(border=True):
        st.markdown("**Demo order**")
        st.write(
            f"**Item:** {order['product_name']}  \n"
            f"**Quantity:** {order['quantity']}  \n"
            f"**Total:** ${order['total']:.2f}"
        )
        col1, col2 = st.columns(2)
        with col1:
            if st.button("Confirm", type="primary", use_container_width=True):
                res = confirm_order(order["order_id"])
                if "error" in res:
                    st.error(res["error"])
                else:
                    st.session_state.pending_order = None
                    st.session_state.messages.append(
                        {
                            "role": "assistant",
                            "content": f"✅ Demo order **#{res['order_id']}** confirmed!",
                            "products": [],
                        }
                    )
                    st.rerun()
        with col2:
            if st.button("Cancel", use_container_width=True):
                res = cancel_order(order["order_id"])
                if "error" in res:
                    st.error(res["error"])
                else:
                    st.session_state.pending_order = None
                    st.session_state.messages.append(
                        {
                            "role": "assistant",
                            "content": f"❌ Demo order **#{res['order_id']}** cancelled.",
                            "products": [],
                        }
                    )
                    st.rerun()


_init_state()

# --- Sidebar ---
with st.sidebar:
    if st.button("➕ New chat", use_container_width=True):
        _reset_chat()
        st.rerun()

    st.subheader("Try asking")
    for idx, question in enumerate(TRY_ASKING):
        if st.button(question, key=f"try_{idx}", use_container_width=True):
            _handle_prompt(question)
            st.rerun()

# --- Main ---
st.title("🛒 AI Shopping Agent")
st.caption("Try: find me organic honey under $20 with 4.5+ rating, then order the first one.")

for msg_idx, msg in enumerate(st.session_state.messages):
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg["role"] == "assistant" and msg.get("products"):
            _render_product_cards(msg["products"], msg_idx)

_render_pending_order()

if user_input := st.chat_input("What are you looking for?"):
    _handle_prompt(user_input)
    st.rerun()
