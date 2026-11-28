\# ResearchMate – AI-Powered Research Discovery Assistant



ResearchMate is a Python-based research paper discovery application designed to help researchers explore academic literature across multiple disciplines.



It retrieves research papers from the \*\*arXiv API\*\* and ranks them according to their relevance to a user's research topic using \*\*TF-IDF vectorization and cosine similarity\*\*.



The application provides a simple, interactive interface built with Streamlit, allowing users to search for research papers across different academic domains.



\## Features



\- \*\*Multi-Domain Research:\*\* Search across 15 selectable options, covering general research and disciplines such as Civil Engineering, Environmental Science, Physics, Computer Science, Mathematics, Biology, and more.

\- \*\*Research Paper Retrieval:\*\* Fetch academic papers and metadata directly from the arXiv API.

\- \*\*Keyword Expansion:\*\* Expand search terms using domain-specific related keywords to improve retrieval coverage.

\- \*\*Relevance Ranking:\*\* Rank retrieved papers using TF-IDF vectorization and cosine similarity.

\- \*\*Title-Weighted Ranking:\*\* Give greater importance to paper titles during relevance calculation.

\- \*\*Paper Information:\*\* View paper titles, authors, publication dates, abstracts, and arXiv categories.

\- \*\*Direct Access:\*\* Open research papers on arXiv or access their PDF files.



\## Technology Stack



| Technology | Purpose |

|---|---|

| Python | Core programming language |

| Streamlit | Interactive web application |

| arXiv API | Research paper retrieval |

| TF-IDF | Text feature extraction |

| Scikit-learn | Cosine similarity and ranking |

| Git \& GitHub | Version control and project hosting |



\## Supported Research Domains



1\. General Research

2\. Civil Engineering

3\. Environmental Science

4\. Hydrology \& Water Resources

5\. Climate Science \& Meteorology

6\. Computer Science \& AI/ML

7\. Mechanical Engineering

8\. Electrical \& Electronics Engineering

9\. Chemical Engineering

10\. Physics

11\. Mathematics \& Statistics

12\. Biology \& Biotechnology

13\. Medical \& Health Sciences

14\. Economics \& Finance

15\. Social Sciences



\## How It Works



The current research discovery pipeline consists of the following stages:



1\. \*\*User Input:\*\* The user enters a research topic and selects a research domain.

2\. \*\*Keyword Extraction:\*\* Important terms are extracted from the search query.

3\. \*\*Keyword Expansion:\*\* Related terms are added based on the selected research domain.

4\. \*\*Paper Retrieval:\*\* The expanded query is submitted to the arXiv API.

5\. \*\*Text Processing:\*\* Paper titles and abstracts are prepared for relevance analysis.

6\. \*\*Vectorization:\*\* TF-IDF converts the text into numerical feature vectors.

7\. \*\*Similarity Calculation:\*\* Cosine similarity measures the textual similarity between the user's query and each paper.

8\. \*\*Ranking:\*\* Papers are sorted according to their similarity scores and displayed in the application.



\## Installation and Setup



\### Prerequisites



\- Python 3.9 or later

\- Git

\- Internet connection



\### 1. Clone the repository



```bash

git clone https://github.com/shiv1301/ResearchMate.git

```



\### 2. Navigate to the project directory



```bash

cd ResearchMate

```



\### 3. Create a virtual environment



```bash

python -m venv venv

```



\### 4. Activate the virtual environment



\*\*Windows PowerShell:\*\*



```powershell

.\\venv\\Scripts\\Activate.ps1

```



\*\*Windows Command Prompt:\*\*



```cmd

venv\\Scripts\\activate

```



\### 5. Install dependencies



```bash

pip install -r requirements.txt

```



\### 6. Run the application



```bash

streamlit run app.py

```



The application will open in your browser, usually at:



`http://localhost:8501`



\## Project Structure



```text

ResearchMate/

│

├── app.py

│   └── Main Streamlit application

│

├── test\_arxiv.py

│   └── arXiv API testing

│

├── requirements.txt

│   └── Python dependencies

│

├── .gitignore

│   └── Files excluded from version control

│

└── README.md

&#x20;   └── Project documentation

```



\## Current Limitations



\- The current ranking system uses lexical similarity rather than contextual semantic understanding.

\- Search quality depends on the keywords and metadata available through arXiv.

\- arXiv coverage varies across research disciplines.

\- Similarity scores indicate textual similarity and should not be interpreted as probabilities of research relevance.



\## Future Improvements



The following features are planned or under development:



\- Semantic search using transformer-based embeddings.

\- Integration with additional academic paper databases such as Semantic Scholar and OpenAlex.

\- Retrieval-Augmented Generation (RAG) for research paper question answering.

\- PDF extraction and analysis.

\- Paper comparison based on methodology, datasets, and findings.

\- Research gap identification and literature review assistance.

\- Search quality evaluation using metrics such as Precision@K and NDCG.



\## Project Status



\*\*Current Stage:\*\* Working MVP



ResearchMate currently supports multi-domain paper discovery, arXiv retrieval, keyword expansion, and TF-IDF

