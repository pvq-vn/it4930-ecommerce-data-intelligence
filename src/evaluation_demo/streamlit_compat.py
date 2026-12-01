"""Container width arguments for the supported Streamlit versions (>=1.45)."""

from inspect import signature

import streamlit as st


# Tables and charts gained string widths in different releases. Inspect each
# public signature rather than assuming a shared version boundary.
# https://docs.streamlit.io/1.45.0/develop/api-reference/charts/st.altair_chart
STRETCH_KW = ({'width': 'stretch'} if signature(st.dataframe).parameters['width'].default == 'stretch'
              else {'use_container_width': True})
CHART_KW = ({'width': 'stretch'} if 'width' in signature(st.altair_chart).parameters
            else {'use_container_width': True})
