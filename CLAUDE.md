# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**NomadVisa Comparator** is a Streamlit-based MVP for comparing digital nomad visa programs. The tool allows users to interactively filter and compare 20+ visa programs based on income requirements, fees, duration, and region.

**Source:** Based on research from Reddit r/SideProject community feedback about the difficulty of comparing digital nomad visa programs.

**Tech Stack:**
- **Language:** Python
- **Framework:** Streamlit
- **Data Storage:** CSV file or in-code dictionary
- **Deployment:** Streamlit Community Cloud (free)

## Project Structure

The project follows this organization:
- **Main application:** Streamlit app file (to be created as `app.py` or `main.py`)
- **Data:** CSV or JSON file containing visa program information
- **Configuration:** `requirements.txt` for Python dependencies

## Core Data Schema

Each visa program entry should include:
1. Country name
2. Minimum monthly income requirement (USD)
3. Visa application fee (USD)
4. Visa duration (months)
5. Application complexity level (if available)
6. Official source URL

## Key Functional Requirements

### Must-Have Features (MVP)
1. **Interactive table** displaying all visa programs
2. **Sidebar filters:**
   - Slider for maximum application budget
   - Slider for minimum monthly income
   - Multi-select for regions (Europe, Asia, Latin America, etc.)
3. **Column sorting** on any field
4. **Visual highlighting** of best options (e.g., cheapest visa, longest duration)

### UX Principles
- Single-page interface ("one page, one solution")
- No registration or login required
- Clean, minimalist, utilitarian design
- Mobile-responsive layout
- Zero barriers to access

## Development Commands

Since this is a Streamlit project, common commands will be:

```bash
# Install dependencies
pip install -r requirements.txt

# Run the app locally
streamlit run app.py

# Alternative if main file is named differently
streamlit run main.py
```

## Data Collection Notes

Data should be extracted from the Reddit post referenced in MAIN_PLAN.md. Focus on:
- Accurate representation of requirements
- Consistent currency formatting (USD)
- Verified official sources when available
- Clear categorization by region

## Architecture Notes

**Simplicity over perfection:** This is an MVP designed to solve an immediate pain point. Prioritize:
- Speed of development (4-6 hour target)
- Functional filters and sorting
- Clear data presentation
- Working deployment

**Not required for MVP:**
- User authentication
- Database backend
- Complex state management
- Advanced visualizations beyond highlighting

## Deployment

Target platform: **Streamlit Community Cloud**
- Deploy directly from GitHub repository
- Ensure `requirements.txt` includes all dependencies
- Verify mobile responsiveness before sharing

## Success Criteria

The MVP is complete when:
1. Tool is accessible via public URL
2. Users can filter visas (e.g., "all visas under $500 with income requirement under $2000")
3. Display works correctly on mobile devices
4. Data is accurate and sourced from the Reddit research
