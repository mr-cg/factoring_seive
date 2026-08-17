import html
import streamlit as st

from sieve_logic import SieveState


st.set_page_config(
    page_title="Interactive Sieve of Eratosthenes",
    page_icon="🔢",
    layout="wide",
)

PRIME_COLORS = [
    "#67C5FF",  # 2
    "#FF8E8E",  # 3
    "#87DF87",  # 5
    "#FFBE70",  # 7
    "#AF92EE",  # 11
    "#FF8FCB",  # 13
    "#65D4D4",  # 17
    "#E6D25A",  # 19
    "#96B4FF",  # 23
    "#E7A36F",  # 29
    "#9BD8A0",
    "#D7A8FF",
    "#F6A6A6",
    "#83D6C8",
    "#F2C879",
    "#A9B8FF",
    "#E7A7CC",
    "#A9D7EE",
    "#C9D887",
    "#D6B18A",
]


def ensure_state(max_n: int) -> SieveState:
    if "sieve" not in st.session_state:
        st.session_state.sieve = SieveState(max_n=max_n)
    return st.session_state.sieve


def prime_color_map(state: SieveState):
    return {
        p: PRIME_COLORS[i % len(PRIME_COLORS)]
        for i, p in enumerate(state.processed_primes)
    }


def cell_html(n: int, state: SieveState, highlight_primes: bool, color_map: dict) -> str:
    factors = state.prime_factor_bands(n)
    is_prime = state.is_prime_number(n)

    if n == 1:
        background = "#E1E1E1"
        text_color = "#777777"
        font_weight = 500
    elif highlight_primes and is_prime:
        background = "#CFCFCF"
        text_color = "#111111"
        font_weight = 800
    elif factors:
        stops = []
        width = 100 / len(factors)
        for i, p in enumerate(factors):
            start = i * width
            end = (i + 1) * width
            color = color_map[p]
            stops.append(f"{color} {start:.4f}%")
            stops.append(f"{color} {end:.4f}%")
        background = f"linear-gradient(90deg, {', '.join(stops)})"
        text_color = "#111111"
        font_weight = 700 if is_prime else 600
    else:
        background = "#FFFFFF"
        text_color = "#111111"
        font_weight = 700 if is_prime and n in state.processed_primes else 500

    border = "3px solid #111" if (not state.finished and n == state.current_prime) else "1px solid #B8B8B8"

    title = ""
    if factors:
        title = f"Prime divisors shown: {', '.join(map(str, factors))}"
    elif is_prime:
        title = "Prime"

    return f"""
    <div class="sieve-cell" title="{html.escape(title)}"
         style="background:{background}; color:{text_color}; border:{border}; font-weight:{font_weight};">
        {n}
    </div>
    """


def render_grid(state: SieveState, highlight_primes: bool, columns: int):
    color_map = prime_color_map(state)
    cells = "".join(
        cell_html(n, state, highlight_primes, color_map)
        for n in range(1, state.max_n + 1)
    )

    st.markdown(
        f"""
        <style>
            .sieve-grid {{
                display: grid;
                grid-template-columns: repeat({columns}, minmax(46px, 1fr));
                gap: 6px;
                max-width: 980px;
                margin-top: 0.5rem;
            }}
            .sieve-cell {{
                min-height: 52px;
                border-radius: 8px;
                display: flex;
                align-items: center;
                justify-content: center;
                font-family: ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
                font-size: 1.05rem;
                box-sizing: border-box;
                user-select: none;
            }}
            .legend-row {{
                display:flex;
                flex-wrap:wrap;
                gap:8px 14px;
                margin: 0.25rem 0 0.8rem 0;
                align-items:center;
            }}
            .legend-item {{
                display:flex;
                align-items:center;
                gap:6px;
                font-size:0.92rem;
            }}
            .swatch {{
                width:18px;
                height:18px;
                border:1px solid #999;
                border-radius:4px;
            }}
        </style>
        <div class="sieve-grid">{cells}</div>
        """,
        unsafe_allow_html=True,
    )


def render_legend(state: SieveState):
    if not state.processed_primes:
        return
    cmap = prime_color_map(state)
    items = []
    for p in state.processed_primes:
        items.append(
            f'<div class="legend-item"><span class="swatch" style="background:{cmap[p]}"></span><span>{p}</span></div>'
        )
    st.markdown(
        '<div class="legend-row">' + ''.join(items) + '</div>',
        unsafe_allow_html=True,
    )


st.title("Interactive Sieve of Eratosthenes")
st.caption("Each processed prime gets a color. A composite cell shows every processed prime that divides it.")

with st.sidebar:
    st.header("Controls")
    requested_max = st.number_input(
        "Maximum number",
        min_value=10,
        max_value=300,
        value=100,
        step=10,
    )
    highlight_primes = st.toggle("Highlight primes in grey + bold", value=False)
    columns = st.slider("Grid columns", min_value=5, max_value=20, value=10)

    state = ensure_state(int(requested_max))

    if state.max_n != int(requested_max):
        state.reset(int(requested_max))
        st.rerun()

    col1, col2 = st.columns(2)
    with col1:
        if st.button("Next prime", use_container_width=True, disabled=state.finished):
            processed = state.step()
            st.session_state.last_processed = processed
            st.rerun()
    with col2:
        if st.button("Reset", use_container_width=True):
            state.reset(int(requested_max))
            st.session_state.pop("last_processed", None)
            st.rerun()

    if st.button("Run to end", use_container_width=True, disabled=state.finished):
        state.run_to_end()
        st.session_state.last_processed = state.processed_primes[-1] if state.processed_primes else None
        st.rerun()

state = ensure_state(int(requested_max))

if state.finished:
    st.success("Finished. Every composite now shows all of its prime divisors as color bands.")
elif not state.processed_primes:
    st.info("Start with 2. Click **Next prime** to color all multiples of 2.")
else:
    last = st.session_state.get("last_processed")
    if last is not None:
        st.info(f"Processed {last}. Next prime: {state.current_prime}.")

render_legend(state)
render_grid(state, highlight_primes, columns)

with st.expander("How to read the grid"):
    st.markdown(
        """
- Each processed prime gets a unique color.
- A number divisible by several processed primes is split into several color bands.
- Example: after processing 2 and 3, **6** shows both colors.
- After processing 2, 3 and 5, **30** shows three bands.
- Turn on **Highlight primes in grey + bold** to visually isolate all primes.
- The thick black border marks the next prime to process.
        """
    )

with st.expander("Prime list"):
    primes = state.primes_up_to_n()
    st.write(", ".join(map(str, primes)))
