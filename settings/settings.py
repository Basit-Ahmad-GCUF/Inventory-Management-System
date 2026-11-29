class Settings_Manager:
    def __init__(self, database):
        self.db = database

        self.default_settings = {
            "shop_name": "Basit Shop",
            "shop_address": "Basit Main Street",
            "shop_contact": "12345678910",
            "shop_slogan": "Best Shop in Town"
        }
        self.load_default_settings()
        
    def load_default_settings(self):
        query = """
                INSERT OR IGNORE INTO settings (name, value) VALUES (?, ?)
                """
        for name, value in self.default_settings.items():
            self.db.execute(query, (name, value))
            
    def load_settings(self):
        return self.db.fetch_all("SELECT * FROM settings")

    def change_shop_name(self, new_name):
        query = "UPDATE settings  WHERE name = ? SET value = ?"
        self.db.execute(query, ("shop_name", new_name))
        
    def change_shop_address(self, new_address):
        query = "UPDATE settings  WHERE name = ? SET value = ?"
        self.db.execute(query, ("shop_address", new_address))
        
    def change_shop_contact(self, new_contact):
        query = "UPDATE settings  WHERE name = ? SET value = ?"
        self.db.execute(query, ("shop_contact", new_contact))

    def change_shop_slogan(self, new_slogan):
        query = "UPDATE settings  WHERE name = ? SET value = ?"
        self.db.execute(query, ("shop_slogan", new_slogan))