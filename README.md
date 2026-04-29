# Contact Manager 📱



A **complete console-based contact management system** with persistent storage. Add, view, edit, delete, and search contacts effortlessly!

## ✨ Features

| Feature | Description |
|---------|-------------|
| ➕ **Add Contacts** | Store name, phone, and email |
| 📋 **View List** | Display all contacts in formatted table |
| ✏️ **Edit** | Update phone/email selectively |
| 🗑️ **Delete** | Safe deletion with confirmation |
| 🔍 **Search** | Find by name, phone, or email |
| 💾 **Persistent** | Auto-save to `contacts.json` |

## 🚀 Quick Start

**No external dependencies** - uses only Python standard library! 🎉

## 📱 Demo

```
==================================================
📱 CONTACT MANAGER
==================================================
1. Add contact      4. Delete contact
2. View all contacts 5. Search contacts 
3. Edit contact     6. Exit
--------------------------------------------------
Enter your choice (1-6): 2

📋 Contact List:
--------------------------------------------------
👤 John Doe
   📞 +1-555-0123
   ✉️  john@example.com
--------------------------------------------------
👤 Jane Smith
   📞 +1-555-0456
   ✉️  jane@example.com
--------------------------------------------------
```

## 🛠️ How It Works

1. **OOP Design**: `ContactManager` class handles all operations
2. **JSON Storage**: Contacts persist in `contacts.json`
3. **Error Handling**: Validates inputs and handles file corruption
4. **Search**: Full-text search across all fields

## 📁 Project Structure

```
contact-manager/
├── contact_manager.py     # Main application (~200 LOC)
├── contacts.json          # Your contacts database (auto-created)
├── README.md             # This file
└── LICENSE               # MIT License
```

## 🔧 Customization

```python
# Change storage file
manager = ContactManager("my_contacts.json")

# Add programmatically
manager.add_contact("Alice", "+1-555-0789", "alice@test.com")
```

## 🧪 Testing

```bash
# Test the app
python -c "
from contact_manager import ContactManager
mgr = ContactManager()
mgr.add_contact('Test', '123', 'test@test.com')
print(list(mgr.contacts.keys()))  # ['Test']
"
```

## 🤝 Contributing

1. Fork the repo
2. Create feature branch (`git checkout -b feature/add-categories`)
3. Commit changes (`git commit -am 'Add categories support'`)
4. Push (`git push origin feature/add-categories`)
5. Open Pull Request

## 📄 License

[MIT License](LICENSE) - Feel free to use in commercial projects!

## 🙌 Acknowledgments

Built with ❤️ using Python standard library. Perfect for learning **OOP**, **file I/O**, **JSON handling**, and **console UI design**.

***

⭐ **Star this repo if you found it useful!** ⭐

**[Deploy to Replit](https://replit.com)** | **[Try Online Demo](https://replit.com/@username/contact-manager)**

***

<div align="center">
  <sub>Made with Python 🐍 | Questions? Open an issue! 🚀</sub>
</div>
