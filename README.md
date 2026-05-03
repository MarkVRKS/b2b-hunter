# 🚀 B2B Hunter - Lead Parser Pro

<div align="center">

![Version](https://img.shields.io/badge/version-2.0.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Status](https://img.shields.io/badge/status-production-success.svg)

**Professional B2B Lead Generation Platform**

Extract emails, phones, addresses, and social media links from websites automatically.

[Features](#-features) • [Demo](#-demo) • [Installation](#-installation) • [Usage](#-usage) • [API](#-api)

</div>

---

## 🎯 Features

### 🔥 Core Functionality
- **Smart Parsing** - Automatically extracts contact information from websites
- **Deep Search** - Follows `/contacts` pages for better results
- **Async Processing** - Parse multiple URLs simultaneously
- **Lead Scoring** - Automatic quality rating (⭐⭐⭐)
- **Export Options** - JSON, CSV, Excel with formatting

### 💎 Premium UI/UX
- **Modern B2B SaaS Design** - Inspired by Vercel, Stripe, OpenAI
- **Glassmorphism Effects** - Beautiful backdrop-filter UI
- **Live Terminal** - Real-time parsing logs with color coding
- **Drag & Drop** - Upload .txt or .csv files with URLs
- **One-Click Copy** - Copy emails/phones to clipboard instantly
- **Advanced Filters** - Filter by email, phone, lead score
- **Social Icons** - VK, Telegram, Instagram, Facebook support

### 📊 Data Collection
- 📧 **Email addresses** with validation
- ☎️ **Phone numbers** with normalization (7XXXXXXXXXX format)
- 📍 **Physical addresses** with smart pattern matching
- 🔗 **Social media** links (VK, Telegram, Instagram, Facebook, Twitter, YouTube)

---

## 📸 Demo

### Command Center
![Command Center](https://via.placeholder.com/800x400/0F172A/3B82F6?text=Command+Center)

### Live Terminal
![Live Terminal](https://via.placeholder.com/800x200/000000/10B981?text=Live+Terminal)

### Results Table
![Results Table](https://via.placeholder.com/800x400/1E293B/3B82F6?text=Results+Table)

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- Modern web browser (Chrome, Firefox, Edge)
- Internet connection

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/MarkVRKS/b2b-hunter.git
cd b2b-hunter
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Run the server**
```bash
python backend/app.py
```

4. **Open in browser**
```
http://localhost:5000
```

### Windows Quick Start
Just double-click `start.bat` - it will install dependencies and start the server automatically!

---

## 💻 Usage

### Web Interface

1. **Enter URLs** - Paste one or multiple URLs (one per line)
2. **Or Drag & Drop** - Drop a .txt or .csv file with URLs
3. **Configure Settings** - Toggle deep search, phone normalization, social extraction
4. **Start Parsing** - Click "Start Lead Collection"
5. **Watch Live Logs** - See real-time parsing progress in terminal
6. **Filter Results** - Use filters to find hot leads
7. **Export Data** - Download as JSON, CSV, or Excel

### Command Line Demo

```bash
python demo.py
```

This will parse example URLs and display results in terminal.

### Example URLs for Testing
```
http://aqua.piterland.ru/
https://water-land.ru/
```

---

## 🔧 API Documentation

### POST `/api/parse`
Parse a list of URLs and extract contact information.

**Request:**
```json
{
  "urls": [
    "https://example.com",
    "https://another-site.com"
  ]
}
```

**Response:**
```json
{
  "status": "success",
  "results": [
    {
      "url": "https://example.com",
      "status": "success",
      "emails": ["info@example.com"],
      "phones": ["79991234567"],
      "addresses": ["г. Москва, ул. Примерная, д. 1"],
      "socials": ["https://vk.com/example"],
      "timestamp": 1777809244.663504
    }
  ],
  "total": 1
}
```

### POST `/api/export/json`
Export results as JSON file.

### POST `/api/export/csv`
Export results as CSV file (UTF-8 with BOM for Excel compatibility).

### POST `/api/export/excel`
Export results as Excel file with formatting and styles.

---

## 🏗️ Project Structure

```
b2b-hunter/
├── backend/
│   ├── app.py              # Flask API server
│   └── parser.py           # Parsing logic
├── templates/
│   └── index.html          # Main page
├── static/
│   ├── css/
│   │   └── style.css       # Premium B2B SaaS styles
│   └── js/
│       └── app.js          # Frontend logic
├── requirements.txt        # Python dependencies
├── start.bat              # Windows quick start
├── demo.py                # CLI demo script
└── README.md              # This file
```

---

## 🎨 Design System

### Colors
- **Primary Background**: `#0F172A` (Deep dark)
- **Secondary Background**: `#1E293B` (Dark gray)
- **Accent**: `#3B82F6` (Electric blue)
- **Success**: `#10B981` (Emerald green)
- **Warning**: `#F59E0B` (Yellow)
- **Error**: `#EF4444` (Red)

### Typography
- **Inter** - Main text (perfect readability)
- **JetBrains Mono** - Code, emails, phones (technical look)

### Effects
- Glassmorphism with `backdrop-filter`
- Smooth animations (0.2-0.3s)
- Glow effects on buttons
- Hover states on all interactive elements

---

## 📊 Lead Scoring System

The parser automatically rates lead quality:

- ⭐ **Cold Lead** - Only social media links
- ⭐⭐ **Warm Lead** - Email OR phone
- ⭐⭐⭐ **Hot Lead** - Email + Phone + Address

---

## 🛠️ Technologies

### Backend
- **Python 3.8+**
- **Flask 3.0.0** - Web framework
- **BeautifulSoup4 4.12.2** - HTML parsing
- **aiohttp 3.9.1** - Async HTTP requests
- **openpyxl 3.1.2** - Excel export
- **lxml 5.1.0** - Fast XML/HTML parsing

### Frontend
- **Vanilla JavaScript** (ES6+)
- **CSS3** (Grid, Flexbox, Animations)
- **Google Fonts** (Inter, JetBrains Mono)
- **Fetch API** for backend communication

---

## 💼 Commercial Use

This parser is perfect for:

- 📈 **Lead Generation Agencies**
- 📈 **B2B Sales Teams**
- 📈 **Marketing Research**
- 📈 **Recruitment Companies**
- 📈 **Competitor Analysis**

### Monetization Models
- SaaS Subscription: $29-199/month
- One-time License: $299-2,999
- API Access: $0.10 per URL
- Custom Solutions: from $5,000

---

## 🔒 Security & Legal

- ✅ Validates all input data
- ✅ Timeout protection (15 seconds)
- ✅ Error handling for all operations
- ✅ CORS configuration
- ⚠️ Use only for legal purposes
- ⚠️ Respect robots.txt
- ⚠️ Don't overload target websites

---

## 🚧 Roadmap

### Priority 1
- [ ] User authentication
- [ ] Database for results storage
- [ ] Parsing history
- [ ] Task scheduler

### Priority 2
- [ ] JavaScript site parsing (Selenium)
- [ ] Proxy support
- [ ] API keys for external access
- [ ] CRM integration (Bitrix24, AmoCRM)

### Priority 3
- [ ] Machine learning for better accuracy
- [ ] Mobile app
- [ ] Telegram bot
- [ ] Browser extension

---

## 📝 License

MIT License - see [LICENSE](LICENSE) file for details.

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

---

## 📞 Support

- 🐛 **Issues**: [GitHub Issues](https://github.com/MarkVRKS/b2b-hunter/issues)
- 💬 **Discussions**: [GitHub Discussions](https://github.com/MarkVRKS/b2b-hunter/discussions)

---

## ⭐ Show Your Support

If you find this project useful, please give it a star! ⭐

---

<div align="center">

**Made with ❤️ for B2B professionals**

[⬆ Back to Top](#-b2b-hunter---lead-parser-pro)

</div>
