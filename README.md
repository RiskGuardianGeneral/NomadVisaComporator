# 🌍 Digital Nomad Visa Comparator

**Find your perfect digital nomad visa in 10 seconds!**

An interactive web tool to compare 30+ digital nomad visa programs from around the world. Built based on research from the Reddit community.

![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

## ✨ Features

- 📊 **Interactive table** with 30+ visa programs
- 🔍 **Powerful filters:**
  - Maximum visa application fee
  - Maximum monthly income requirement
  - Region selection (Europe, Asia, Latin America, Africa)
  - Difficulty level (Easy, Medium, Hard)
  - Family-friendly options
- ⭐ **Auto-highlights** best visa options
- 📱 **Mobile responsive** design
- 🚀 **Zero barriers** - no registration required

## 🎯 Quick Start

### Run Locally

```bash
# Clone the repository
git clone https://github.com/RiskGuardianGeneral/NomadVisaComporator.git
cd NomadVisaComporator

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
```

Open your browser at `http://localhost:8501`

## 📊 Data Coverage

The database includes information for each visa program:

- **Country** - destination country
- **Minimum Income** - required monthly income (USD)
- **Visa Fee** - application fee (USD)
- **Duration** - visa validity period (months)
- **Complexity** - application difficulty (Easy/Medium/Hard)
- **Region** - geographical region
- **Family Support** - whether dependents are allowed
- **Notes** - important additional information
- **Source** - link to official information

### Statistics

- 🇪🇺 **Europe:** 12 visas
- 🌎 **Latin America:** 8 visas
- 🌏 **Asia:** 6 visas
- 🌍 **Africa:** 4 visas

**Price range:** $70 - $2,000
**Income requirements:** $685 - $7,000/month
**Duration:** 6 - 60 months

## 🏆 Top Visa Options

### Most Affordable (by fee)
1. **Croatia** - $70 (income: $2,400/mo)
2. **Portugal** - $75 (income: $700/mo) ⭐ Best value!
3. **Greece** - $75 (income: $3,500/mo)

### Lowest Income Requirements
1. **Colombia** - $685/mo ⭐ Lowest threshold!
2. **Portugal** - $700/mo
3. **Ecuador** - $1,350/mo

### Longest Duration
1. **Indonesia** - 60 months (5 years!) ⭐
2. **Greece** - 24 months
3. **Norway** - 24 months

## 🛠️ Technology Stack

- **Python 3.8+**
- **Streamlit** - web framework
- **Pandas** - data processing

## 📁 Project Structure

```
nomadvisa-comparator/
├── app.py              # Main Streamlit application
├── data/
│   └── visas.csv      # Visa database
├── requirements.txt    # Python dependencies
├── README.md          # This file
├── CLAUDE.md          # Instructions for Claude Code
└── .gitignore         # Git ignore rules
```

## 🚀 Deploy to Streamlit Cloud

1. Push code to GitHub (already done!)
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub account
4. Select this repository and `app.py` as the main file
5. Click "Deploy"!

Your app will be live at `https://yourapp.streamlit.app` in 2-3 minutes.

## 🤝 Contributing

Found incorrect data? Want to add a new visa program?

- Open an Issue with details
- Or submit a Pull Request with updates to `data/visas.csv`

## 💡 Use Cases

**Budget Travel:**
- Set max fee: $200
- Set max income: $2,000
- Result: Colombia, Portugal, Brazil, Argentina

**Family Visas in Europe:**
- Region: Europe
- Family support: Yes only
- Result: Spain, Croatia, Italy, Malta, Greece, Romania

**Long-term Stay:**
- Sort by "Duration" column
- Result: Indonesia (60 months!), Greece/Norway (24 months)

## 📄 License

MIT License - free for personal and commercial use.

## 🙏 Acknowledgments

Built in response to Reddit r/SideProject community needs, where users struggled to compare different digital nomad visa programs.

Data sourced from official government websites and community research.

---

**Made with ❤️ for the digital nomad community**

⭐ **Star this repo** if you found it helpful!
