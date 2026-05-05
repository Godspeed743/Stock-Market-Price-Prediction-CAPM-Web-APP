from pptx import Presentation
from pptx.util import Inches

# Create a presentation object
prs = Presentation()

# Slide 1: Title Slide
slide = prs.slides.add_slide(prs.slide_layouts[0])
title = slide.shapes.title
subtitle = slide.placeholders[1]
title.text = "Trading Guide App"
subtitle.text = "A Streamlit-based application for stock analysis and CAPM calculations\nPresented to Mentor"

# Slide 2: Project Overview
slide = prs.slides.add_slide(prs.slide_layouts[1])
shapes = slide.shapes
title_shape = shapes.title
body_shape = shapes.placeholders[1]
title_shape.text = "Project Overview"
tf = body_shape.text_frame
tf.text = "This project is a comprehensive trading application built using Streamlit. It provides tools for stock information retrieval, technical analysis, and financial modeling using the Capital Asset Pricing Model (CAPM)."

# Slide 3: Key Features
slide = prs.slides.add_slide(prs.slide_layouts[1])
shapes = slide.shapes
title_shape = shapes.title
body_shape = shapes.placeholders[1]
title_shape.text = "Key Features"
tf = body_shape.text_frame
tf.text = "1. Stock Information: Detailed company info, sector, employees, website.\n2. Stock Prediction: Forecasting closing prices for next 30 days.\n3. CAPM Return: Calculate expected returns based on risk.\n4. CAPM Beta: Compute beta and expected return for individual stocks.\n5. Interactive Charts: Candlestick, line charts with indicators like RSI, MACD."

# Slide 4: Technologies Used
slide = prs.slides.add_slide(prs.slide_layouts[1])
shapes = slide.shapes
title_shape = shapes.title
body_shape = shapes.placeholders[1]
title_shape.text = "Technologies Used"
tf = body_shape.text_frame
tf.text = "- Streamlit: For building the web interface.\n- Pandas: Data manipulation.\n- YFinance: Stock data fetching.\n- Plotly: Interactive visualizations.\n- TA Library: Technical analysis indicators.\n- Pandas-TA: Additional TA functions.\n- NumPy: Numerical computations."

# Slide 5: Application Structure
slide = prs.slides.add_slide(prs.slide_layouts[1])
shapes = slide.shapes
title_shape = shapes.title
body_shape = shapes.placeholders[1]
title_shape.text = "Application Structure"
tf = body_shape.text_frame
tf.text = "- Main App (Trading_App.py): Home page with overview.\n- Stock Analysis Page: Input ticker, view info, charts, indicators.\n- CAPM Return Page: Select stocks, calculate beta and returns.\n- Utilities: Helper functions for plotting and calculations."

# Slide 6: How to Run
slide = prs.slides.add_slide(prs.slide_layouts[1])
shapes = slide.shapes
title_shape = shapes.title
body_shape = shapes.placeholders[1]
title_shape.text = "How to Run the Application"
tf = body_shape.text_frame
tf.text = "1. Install Python 3.7+.\n2. Install dependencies: pip install streamlit pandas yfinance plotly ta pandas-ta numpy.\n3. Run: streamlit run Trading_App.py.\n4. Access at http://localhost:8501."

# Slide 7: Conclusion
slide = prs.slides.add_slide(prs.slide_layouts[1])
shapes = slide.shapes
title_shape = shapes.title
body_shape = shapes.placeholders[1]
title_shape.text = "Conclusion"
tf = body_shape.text_frame
tf.text = "This app serves as a valuable tool for investors to analyze stocks and understand CAPM. It demonstrates integration of financial data APIs, data visualization, and web app development with Python."

# Save the presentation
prs.save('Trading_App_Presentation.pptx')
print("PPT created successfully: Trading_App_Presentation.pptx")
