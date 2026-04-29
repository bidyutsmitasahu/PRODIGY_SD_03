import json
import os
from typing import Dict, List, Optional

class ContactManager:
    def __init__(self, filename: str = "contacts.json"):
        self.filename = filename
        self.contacts: Dict[str, Dict[str, str]] = {}
        self.load_contacts()
    
    def load_contacts(self):
        """Load contacts from JSON file if it exists."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as f:
                    self.contacts = json.load(f)
            except (json.JSONDecodeError, KeyError):
                self.contacts = {}
    
    def save_contacts(self):
        """Save contacts to JSON file."""
        with open(self.filename, 'w') as f:
            json.dump(self.contacts, f, indent=2)
    
    def add_contact(self, name: str, phone: str, email: str):
        """Add a new contact."""
        self.contacts[name] = {
            'phone': phone,
            'email': email
        }
        self.save_contacts()
        print(f"✅ Contact '{name}' added successfully!")
    
    def view_contacts(self):
        """Display all contacts."""
        if not self.contacts:
            print("📭 No contacts found.")
            return
        
        print("\n📋 Contact List:")
        print("-" * 50)
        for name, details in self.contacts.items():
            print(f"👤 {name}")
            print(f"   📞 {details['phone']}")
            print(f"   ✉️  {details['email']}")
            print("-" * 50)
    
    def edit_contact(self, name: str):
        """Edit an existing contact."""
        if name not in self.contacts:
            print(f"❌ Contact '{name}' not found.")
            return
        
        print(f"\nEditing contact: {name}")
        print("Leave blank to keep current value.")
        
        phone = input(f"Enter new phone (current: {self.contacts[name]['phone']}): ").strip()
        if phone:
            self.contacts[name]['phone'] = phone
        
        email = input(f"Enter new email (current: {self.contacts[name]['email']}): ").strip()
        if email:
            self.contacts[name]['email'] = email
        
        self.save_contacts()
        print("✅ Contact updated successfully!")
    
    def delete_contact(self, name: str):
        """Delete a contact."""
        if name not in self.contacts:
            print(f"❌ Contact '{name}' not found.")
            return
        
        confirm = input(f"Delete '{name}'? (y/N): ").strip().lower()
        if confirm == 'y':
            del self.contacts[name]
            self.save_contacts()
            print("✅ Contact deleted successfully!")
        else:
            print("❌ Deletion cancelled.")
    
    def search_contact(self, query: str) -> List[str]:
        """Search contacts by name, phone, or email."""
        results = []
        query_lower = query.lower()
        
        for name, details in self.contacts.items():
            if (query_lower in name.lower() or 
                query_lower in details['phone'].lower() or 
                query_lower in details['email'].lower()):
                results.append(name)
        return results

def main():
    manager = ContactManager()
    
    while True:
        print("\n" + "="*50)
        print("📱 CONTACT MANAGER")
        print("="*50)
        print("1. Add contact")
        print("2. View all contacts")
        print("3. Edit contact")
        print("4. Delete contact")
        print("5. Search contacts")
        print("6. Exit")
        print("-"*50)
        
        choice = input("Enter your choice (1-6): ").strip()
        
        if choice == '1':
            name = input("Enter name: ").strip()
            if not name:
                print("❌ Name cannot be empty.")
                continue
            phone = input("Enter phone: ").strip()
            email = input("Enter email: ").strip()
            manager.add_contact(name, phone, email)
        
        elif choice == '2':
            manager.view_contacts()
        
        elif choice == '3':
            name = input("Enter name to edit: ").strip()
            manager.edit_contact(name)
        
        elif choice == '4':
            name = input("Enter name to delete: ").strip()
            manager.delete_contact(name)
        
        elif choice == '5':
            query = input("Enter search term: ").strip()
            results = manager.search_contact(query)
            if results:
                print(f"\nFound {len(results)} match(es):")
                for name in results:
                    details = manager.contacts[name]
                    print(f"👤 {name} - {details['phone']} - {details['email']}")
            else:
                print("❌ No contacts found.")
        
        elif choice == '6':
            print("👋 Goodbye!")
            break
        
        else:
            print("❌ Invalid choice. Please try again.")

if __name__ == "__main__":
    main()