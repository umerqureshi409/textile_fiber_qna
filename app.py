import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Textile Fiber Q&A Assistant",
    page_icon="🧵",
    layout="wide",
)

# Knowledge base covering natural and synthetic fibers & core concepts
FIBER_KB = [
    {
        "id": "cotton_structure",
        "category": "Natural Fibers",
        "fiber": "Cotton",
        "question": "What are the key structural and physical properties of cotton fiber?",
        "keywords": ["cotton", "cellulose", "convolutions", "natural", "moisture regain", "strength"],
        "summary": "Cotton is a staple natural cellulosic fiber known for comfort, breathability, and moderate strength.",
        "details": [
            "Polymer composition: ~88–96% cellulose with natural waxes, pectins, and proteins on the outer cuticle.",
            "Morphology: Ribbon-like cross-section with natural convolutions (twists) that aid spinning cohesion.",
            "Moisture regain: Standard commercial regain is around 7–8.5%; wet strength increases compared to dry strength.",
            "Thermal & care behavior: Withstands high ironing temperatures; burns like paper with a light ash residue.",
        ],
        "applications": "Casual wear, shirts, bed linens, towels, denim, and medical gauze.",
    },
    {
        "id": "wool_keratin",
        "category": "Natural Fibers",
        "fiber": "Wool",
        "question": "Why does wool offer high elasticity, crimp, and thermal insulation?",
        "keywords": ["wool", "keratin", "crimp", "elasticity", "scale", "protein", "insulation"],
        "summary": "Wool is a natural protein (keratin) fiber with 3D crimp and overlapping cuticle scales that trap air.",
        "details": [
            "Polymer structure: Helical keratin chains with disulfide cross-links providing high resilience and elasticity.",
            "Surface & crimp: Overlapping scales create directional friction (felting tendency), while natural crimp improves loft.",
            "Moisture regain: High regain (~13–18% depending on type), absorbing moisture vapor before feeling damp.",
            "Thermal behavior: Low thermal conductivity and high bulk trap still air for warmth.",
        ],
        "applications": "Winter sweaters, suits, blankets, carpets, and technical thermal layers.",
    },
    {
        "id": "silk_fibroin",
        "category": "Natural Fibers",
        "fiber": "Silk",
        "question": "What gives mulberry silk its luster, smoothness, and high tensile strength?",
        "keywords": ["silk", "fibroin", "sericin", "luster", "filament", "protein", "strength"],
        "summary": "Cultivated silk is a continuous natural protein filament composed of fibroin coated with sericin gum.",
        "details": [
            "Structure: Triangular smooth cross-section acts like a prism, reflecting light for natural luster.",
            "Strength & elongation: High tenacity among natural fibers with moderate elasticity; loses some strength when wet.",
            "Degumming: Raw silk contains sericin gum, which is removed during processing to reveal soft fibroin.",
            "Moisture regain: Typically around 10–11%, balancing comfort with crisp drape.",
        ],
        "applications": "Formal wear, scarves, ties, linings, and luxury fabrics.",
    },
    {
        "id": "polyester_pet",
        "category": "Synthetic Fibers",
        "fiber": "Polyester (PET)",
        "question": "How does polyester perform in durability, wrinkle resistance, and moisture absorption?",
        "keywords": ["polyester", "pet", "synthetic", "wrinkle", "hydrophobic", "durability", "thermoplastic"],
        "summary": "Polyester (polyethylene terephthalate) is a strong, low-moisture synthetic fiber with excellent dimensional stability.",
        "details": [
            "Polymer & spinning: Melt-spun from PET; circular cross-section and controllable crystallinity.",
            "Moisture behavior: Very low moisture regain (~0.4%), making it quick-drying but less breathable on its own.",
            "Mechanical & thermal traits: High tensile strength, abrasion resistance, low shrinkage, and heat-settable pleats.",
            "Blending: Frequently blended with cotton to combine cotton comfort with polyester durability and wrinkle resistance.",
        ],
        "applications": "Activewear, outerwear, blends with cotton, home textiles, and industrial yarns.",
    },
    {
        "id": "nylon_polyamide",
        "category": "Synthetic Fibers",
        "fiber": "Nylon (Polyamide)",
        "question": "What makes nylon stand out for toughness, abrasion resistance, and elasticity?",
        "keywords": ["nylon", "polyamide", "abrasion", "toughness", "elastic recovery", "synthetic"],
        "summary": "Nylon is a synthetic polyamide fiber prized for high toughness, elasticity, and exceptional abrasion resistance.",
        "details": [
            "Chemistry: Amide groups (-CONH-) form strong hydrogen bonds between chains while allowing good elastic recovery.",
            "Strength & abrasion: High strength-to-weight ratio and superior resistance to repeated flexing and rubbing.",
            "Moisture & light: Regain is around 4–4.5%; prolonged UV exposure can degrade strength without stabilizers.",
            "Thermoplasticity: Can be heat-set and textured for bulk and stretch.",
        ],
        "applications": "Hosiery, ropes, tire cord, luggage, swimwear, and activewear.",
    },
    {
        "id": "acrylic_pan",
        "category": "Synthetic Fibers",
        "fiber": "Acrylic",
        "question": "Why is acrylic often used as a wool-like substitute in knitwear and blankets?",
        "keywords": ["acrylic", "polyacrylonitrile", "wool substitute", "bulk", "knitwear", "synthetic"],
        "summary": "Acrylic is a lightweight, bulky synthetic fiber that mimics wool's warmth and soft hand at lower cost.",
        "details": [
            "Composition: Made primarily from acrylonitrile polymer; commonly wet-spun or dry-spun.",
            "Bulk & hand: High bulkiness with a soft, warm feel similar to wool without felting shrinkage.",
            "Moisture & UV: Low moisture regain (~1–2%) with good resistance to sunlight and weather compared to many fibers.",
            "Limitations: Lower abrasion resistance and higher pilling tendency than nylon or polyester.",
        ],
        "applications": "Sweaters, beanies, fleece blankets, craft yarns, and outdoor awnings.",
    },
    {
        "id": "regain_hysteresis",
        "category": "Fiber Physics",
        "fiber": "Moisture Regain & Hysteresis",
        "question": "What is the difference between moisture regain and sorption hysteresis in textile fibers?",
        "keywords": ["moisture regain", "hysteresis", "relative humidity", "absorption", "desorption", "sorption"],
        "summary": "Moisture regain measures water content relative to bone-dry weight, while hysteresis is the gap between absorption and desorption curves.",
        "details": [
            "Moisture regain (%): ((Weight of moisture in fiber) / (Bone-dry weight of fiber)) x 100 at standard atmosphere.",
            "Absorption vs. desorption: Reaching equilibrium from a dry state (absorption) yields lower regain than drying from a wet state (desorption) at the same relative humidity.",
            "Hysteresis loop: The separation between the two curves reflects molecular and structural adjustment within the fiber.",
            "Practical impact: Affects weight billing, static charge dissipation, dimension stability, and processing behavior.",
        ],
        "applications": "Textile testing labs, spinning and weaving humidity control, and quality assurance.",
    },
]


def match_questions(query: str, selected_category: str, selected_fiber: str) -> list[dict]:
    """Filter and rank knowledge base entries based on filters and search query."""
    filtered = []
    q_clean = query.strip().lower()
    tokens = [t for t in q_clean.replace("?", " ").replace(",", " ").split() if len(t) > 1]

    for item in FIBER_KB:
        if selected_category != "All" and item["category"] != selected_category:
            continue
        if selected_fiber != "All" and item["fiber"] != selected_fiber:
            continue

        if not q_clean:
            filtered.append((1, item))
            continue

        haystack = " ".join([
            item["question"].lower(),
            item["summary"].lower(),
            item["fiber"].lower(),
            item["category"].lower(),
            " ".join(item["keywords"]).lower(),
            " ".join(item["details"]).lower(),
            item["applications"].lower(),
        ])

        score = 0
        if q_clean in haystack:
            score += 10
        for tok in tokens:
            if tok in item["fiber"].lower():
                score += 4
            if any(tok in kw for kw in item["keywords"]):
                score += 3
            if tok in haystack:
                score += 1

        if score > 0:
            filtered.append((score, item))

    filtered.sort(key=lambda pair: pair[0], reverse=True)
    return [item for _, item in filtered]


def render_structured_answer(entry: dict) -> None:
    """Display a clean, structured Q&A response for a fiber topic."""
    st.markdown(f"### {entry['question']}")
    st.caption(f"Category: **{entry['category']}**  |  Topic: **{entry['fiber']}**")
    st.info(entry["summary"])

    st.markdown("**Key Points & Properties:**")
    for point in entry["details"]:
        st.markdown(f"- {point}")

    st.markdown(f"**Common Applications:** {entry['applications']}")


def main() -> None:
    st.title("🧵 Textile Fiber Q&A Assistant")
    st.write(
        "Ask questions or select preset topics about **natural fibers**, **synthetic fibers**, "
        "and **key fiber properties** to view structured answers."
    )

    # Sidebar filters and quick topic selector
    with st.sidebar:
        st.header("Filter & Quick Select")
        categories = ["All", "Natural Fibers", "Synthetic Fibers", "Fiber Physics"]
        selected_category = st.selectbox("Fiber / Topic Category", categories)

        available_fibers = ["All"] + sorted({item["fiber"] for item in FIBER_KB})
        selected_fiber = st.selectbox("Specific Fiber / Topic", available_fibers)

        st.divider()
        preset_questions = [item["question"] for item in FIBER_KB]
        chosen_preset = st.selectbox("Preset Questions", ["— Choose a question —"] + preset_questions)

    # Main input area
    custom_query = st.text_input(
        "Type your question or keyword",
        placeholder="Example: Compare cotton and polyester moisture regain, or ask about wool crimp...",
    )

    # Determine active query
    active_query = custom_query.strip()
    if not active_query and chosen_preset != "— Choose a question —":
        active_query = chosen_preset

    results = match_questions(active_query, selected_category, selected_fiber)

    if active_query:
        st.markdown(f"**Showing results for:** `{active_query}`")

    if not results:
        st.warning(
            "No exact match found for your filter/query combination. "
            "Try clearing the filter in the sidebar or searching keywords like "
            "`cotton`, `wool`, `silk`, `polyester`, `nylon`, `acrylic`, or `moisture regain`."
        )
        return

    # Display primary result prominently, followed by related matches
    render_structured_answer(results[0])

    if len(results) > 1:
        st.divider()
        st.subheader("Related Q&A Topics")
        for related in results[1:]:
            with st.expander(f"{related['fiber']} — {related['question']}"):
                render_structured_answer(related)


if __name__ == "__main__":
    main()
