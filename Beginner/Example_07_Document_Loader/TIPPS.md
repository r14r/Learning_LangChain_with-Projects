# TIPPS

Schritt 1: Grundgeruest
Baue eine minimale Startdatei, die sofort laeuft.

```python
import streamlit as st

st.title("Example 07 Document Loader")
st.write("Step 1: Grundgeruest erstellt.")
```

Schritt 2: Imports und Konstanten
Importiere die benoetigten Module und lege erste Konstanten an.

```python
import streamlit as st
from langchain.document_loaders import TextLoader, PyPDFLoader
from langchain_community.document_loaders import WebBaseLoader

st.title("Example 07 Document Loader")
st.write("Step 2: Kernbausteine geladen.")
```

Schritt 3: Vollstaendiges Programm
Kopiere den finalen Stand aus `app.py` und stelle alle Details fertig.
