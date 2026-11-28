
import re
import arxiv
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


st.set_page_config(
    page_title="ResearchMate",
    page_icon="📚",
    layout="wide"
)

st.title("ResearchMate")
st.subheader("AI-Powered Research Paper Discovery")

st.write(
    "Discover research papers across multiple disciplines "
    "using keyword expansion and relevance ranking."
)


STOP_WORDS = {
    "a", "an", "the", "is", "are", "was", "were",
    "for", "of", "in", "on", "to", "and", "or",
    "with", "using", "based", "by", "from", "how",
    "what", "which", "that", "this", "through",
    "about", "into", "between", "their", "its"
}


DOMAIN_SYNONYMS = {
    "Civil Engineering": {
        "bridge": ["structural design", "bridge engineering"],
        "concrete": ["reinforced concrete", "cement"],
        "building": ["structural engineering", "construction"],
        "earthquake": ["seismic", "earthquake engineering"],
        "soil": ["geotechnical", "soil mechanics"],
        "pavement": ["highway", "road engineering"],
        "transport": ["traffic", "transportation engineering"],
        "structure": ["structural analysis", "structural design"]
    },

    "Environmental Science": {
        "pollution": ["contamination", "environmental pollution"],
        "air": ["air quality", "atmospheric pollution"],
        "water": ["water quality", "water pollution"],
        "waste": ["waste management", "recycling"],
        "climate": ["climate change", "global warming"],
        "environment": ["ecosystem", "environmental assessment"]
    },

    "Hydrology & Water Resources": {
        "rainfall": ["precipitation", "rain"],
        "precipitation": ["rainfall"],
        "flood": ["flooding", "inundation"],
        "floods": ["flooding", "inundation"],
        "drought": ["water scarcity", "dry spell"],
        "river": ["streamflow", "river discharge"],
        "runoff": ["surface runoff", "streamflow"],
        "basin": ["watershed", "catchment"],
        "groundwater": ["aquifer", "ground water"],
        "hydrology": ["hydrological", "watershed"],
        "dam": ["reservoir", "dam operation"],
        "water": ["water resources", "water management"]
    },

    "Climate Science & Meteorology": {
        "weather": ["meteorological", "atmospheric"],
        "rainfall": ["precipitation", "rain"],
        "monsoon": ["seasonal rainfall", "monsoon circulation"],
        "temperature": ["warming", "thermal"],
        "climate": ["climate change", "climate variability"],
        "cyclone": ["tropical cyclone", "storm"],
        "forecast": ["prediction", "weather forecasting"]
    },

    "Computer Science & AI/ML": {
        "machine learning": ["deep learning", "artificial intelligence"],
        "neural": ["neural networks", "deep neural networks"],
        "language": ["natural language processing", "NLP"],
        "vision": ["computer vision", "image processing"],
        "algorithm": ["computational method", "optimization"],
        "database": ["data management", "database systems"],
        "learning": ["machine learning", "representation learning"],
        "artificial": ["artificial intelligence", "AI"]
    },

    "Mechanical Engineering": {
        "engine": ["combustion", "internal combustion"],
        "fluid": ["fluid mechanics", "fluid dynamics"],
        "thermal": ["heat transfer", "thermodynamics"],
        "robot": ["robotics", "mechanical systems"],
        "manufacturing": ["production", "industrial manufacturing"],
        "vibration": ["mechanical vibration", "dynamic systems"],
        "turbine": ["turbomachinery", "rotating machinery"]
    },

    "Electrical & Electronics Engineering": {
        "power": ["power systems", "electric power"],
        "circuit": ["electronic circuits", "circuit design"],
        "signal": ["signal processing", "digital signals"],
        "communication": ["wireless communication", "telecommunication"],
        "control": ["control systems", "automation"],
        "electrical": ["electrical systems", "electric engineering"],
        "semiconductor": ["microelectronics", "integrated circuits"]
    },

    "Chemical Engineering": {
        "reaction": ["chemical reaction", "reactor"],
        "catalyst": ["catalysis", "catalytic"],
        "separation": ["membrane separation", "distillation"],
        "polymer": ["polymer science", "polymerization"],
        "process": ["process engineering", "chemical processes"],
        "chemical": ["chemical processing", "chemical technology"]
    },

    "Physics": {
        "quantum": ["quantum mechanics", "quantum physics"],
        "particle": ["particle physics", "high energy physics"],
        "optics": ["photonics", "optical physics"],
        "nuclear": ["nuclear physics", "nuclear energy"],
        "gravity": ["gravitation", "general relativity"],
        "magnetic": ["magnetism", "magnetic fields"],
        "energy": ["energy physics", "physical systems"]
    },

    "Mathematics & Statistics": {
        "statistics": ["statistical analysis", "probability"],
        "optimization": ["mathematical optimization", "operations research"],
        "equation": ["differential equations", "mathematical modelling"],
        "regression": ["statistical learning", "predictive modelling"],
        "numerical": ["numerical methods", "computational mathematics"],
        "probability": ["stochastic processes", "statistical theory"],
        "mathematical": ["mathematical modelling", "applied mathematics"]
    },

    "Biology & Biotechnology": {
        "genetic": ["genomics", "gene"],
        "protein": ["proteomics", "protein structure"],
        "cell": ["cell biology", "cellular"],
        "biotechnology": ["biological engineering", "bioengineering"],
        "microbial": ["microbiology", "microorganisms"],
        "biological": ["biological systems", "life sciences"],
        "genome": ["genomics", "genetic sequencing"]
    },

    "Medical & Health Sciences": {
        "disease": ["clinical research", "medical diagnosis"],
        "cancer": ["oncology", "tumor"],
        "health": ["healthcare", "public health"],
        "diagnosis": ["medical imaging", "diagnostic"],
        "drug": ["pharmaceutical", "drug discovery"],
        "patient": ["clinical outcomes", "patient care"],
        "medical": ["medicine", "clinical"]
    },

    "Economics & Finance": {
        "market": ["financial markets", "market analysis"],
        "economic": ["macroeconomics", "microeconomics"],
        "finance": ["financial modelling", "investment"],
        "inflation": ["price stability", "monetary policy"],
        "trade": ["international trade", "commerce"],
        "bank": ["banking", "financial institutions"],
        "investment": ["portfolio management", "asset allocation"]
    },

    "Social Sciences": {
        "society": ["social science", "social systems"],
        "education": ["learning outcomes", "educational research"],
        "population": ["demographics", "population studies"],
        "urban": ["urban planning", "urban development"],
        "behavior": ["human behavior", "social behavior"],
        "social": ["social science", "social networks"],
        "policy": ["public policy", "policy analysis"]
    }
}


def extract_keywords(query):
    words = re.findall(r"[A-Za-z0-9-]+", query.lower())

    return [
        word for word in words
        if word not in STOP_WORDS
    ]


def build_arxiv_query(user_query, domain):
    keywords = extract_keywords(user_query)

    if not keywords:
        return ""

    search_terms = set(keywords)

    if domain != "General Research":
        synonyms = DOMAIN_SYNONYMS.get(domain, {})

        for word in keywords:
            search_terms.update(
                synonyms.get(word, [])
            )

        query_lower = user_query.lower()

        for phrase, related_terms in synonyms.items():
            if phrase in query_lower:
                search_terms.update(related_terms)

    return " OR ".join(
        f'all:"{term}"' if " " in term else f"all:{term}"
        for term in sorted(search_terms)
    )


def fetch_papers(user_query, domain, max_results):
    query = build_arxiv_query(user_query, domain)

    if not query:
        return []

    search = arxiv.Search(
        query=query,
        max_results=max_results,
        sort_by=arxiv.SortCriterion.Relevance
    )

    client = arxiv.Client(
        page_size=50,
        delay_seconds=3,
        num_retries=3
    )

    papers = []
    seen_ids = set()

    for result in client.results(search):
        paper_id = result.entry_id

        if paper_id in seen_ids:
            continue

        seen_ids.add(paper_id)

        papers.append({
            "title": result.title,
            "abstract": result.summary.replace("\n", " "),
            "authors": [author.name for author in result.authors],
            "published": result.published.strftime("%d %B %Y"),
            "url": result.entry_id,
            "pdf": result.pdf_url,
            "categories": result.categories
        })

    return papers


def rank_papers(user_query, papers):
    if not papers:
        return []

    paper_texts = []

    for paper in papers:
        weighted_title = (paper["title"] + " ") * 3

        paper_texts.append(
            weighted_title + paper["abstract"]
        )

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2),
        sublinear_tf=True
    )

    vectors = vectorizer.fit_transform(
        [user_query] + paper_texts
    )

    similarities = cosine_similarity(
        vectors[0:1],
        vectors[1:]
    )[0]

    ranked_indices = similarities.argsort()[::-1]

    ranked_papers = []

    for index in ranked_indices:
        paper = papers[index].copy()
        paper["score"] = float(similarities[index])
        ranked_papers.append(paper)

    return ranked_papers


with st.sidebar:
    st.header("Search Settings")

    domain_options = [
        "General Research",
        "Civil Engineering",
        "Environmental Science",
        "Hydrology & Water Resources",
        "Climate Science & Meteorology",
        "Computer Science & AI/ML",
        "Mechanical Engineering",
        "Electrical & Electronics Engineering",
        "Chemical Engineering",
        "Physics",
        "Mathematics & Statistics",
        "Biology & Biotechnology",
        "Medical & Health Sciences",
        "Economics & Finance",
        "Social Sciences"
    ]

    domain = st.selectbox(
        "Select Research Domain",
        domain_options
    )

    max_results = st.slider(
        "Number of papers to retrieve",
        min_value=10,
        max_value=50,
        value=30,
        step=10
    )

    st.divider()

    st.caption("Source: arXiv")
    st.caption("Retrieval: Keyword expansion")
    st.caption("Ranking: TF-IDF + Cosine Similarity")


with st.form("research_search"):
    user_query = st.text_input(
        "What research topic are you interested in?",
        placeholder="Example: Machine learning for rainfall prediction"
    )

    submitted = st.form_submit_button(
        "Search Research Papers",
        type="primary"
    )


if submitted:
    if not user_query.strip():
        st.warning("Please enter a research topic.")

    else:
        try:
            with st.spinner("Searching research papers..."):
                papers = fetch_papers(
                    user_query,
                    domain,
                    max_results
                )

            if not papers:
                st.warning(
                    "No papers found. Try changing your search terms."
                )

            else:
                with st.spinner("Ranking research papers..."):
                    ranked_papers = rank_papers(
                        user_query,
                        papers
                    )

                st.success(
                    f"Found and ranked {len(ranked_papers)} papers."
                )

                st.caption(
                    f"Domain: {domain} | "
                    f"Ranking method: TF-IDF"
                )

                st.markdown("### Search Results")

                for i, paper in enumerate(ranked_papers, start=1):
                    with st.container(border=True):
                        st.markdown(
                            f"#### {i}. {paper['title']}"
                        )

                        st.caption(
                            f"Relevance score: {paper['score']:.3f}"
                        )

                        st.caption(
                            f"Published: {paper['published']}"
                        )

                        authors = ", ".join(
                            paper["authors"][:5]
                        )

                        if len(paper["authors"]) > 5:
                            authors += " and others"

                        st.write(f"**Authors:** {authors}")

                        with st.expander("Read Abstract"):
                            st.write(paper["abstract"])

                        st.write(
                            "**Categories:** "
                            + ", ".join(paper["categories"])
                        )

                        col1, col2 = st.columns(2)

                        with col1:
                            st.markdown(
                                f"[Read on arXiv]({paper['url']})"
                            )

                        with col2:
                            st.markdown(
                                f"[Download PDF]({paper['pdf']})"
                            )


        except Exception as error:
            st.error("Something went wrong.")
            st.exception(error)


st.divider()

st.caption(
    "ResearchMate is an independent research discovery prototype. "
    "Paper metadata is retrieved from arXiv."
)
