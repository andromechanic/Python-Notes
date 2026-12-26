# Streamlit

Install the dependencies listed in the main README. From this directory run `python -m streamlit run app.py`. Then try `widgets.py` for input and CSV uploads or `classification.py` for a model-driven interface.

Streamlit reruns your script when a user changes a widget. Keep values that must survive a rerun in `st.session_state`. Cache deterministic data loads with `st.cache_data` and reusable resources such as fitted models with `st.cache_resource` when appropriate.

## Practice

Add a slider that filters rows by a numeric threshold. Show the number of remaining rows and handle an empty result. Test an uploaded CSV with a missing column. The classifier demonstrates model inference in a UI. To evaluate a classifier, hold out test data before fitting and report metrics on that held-out split.
