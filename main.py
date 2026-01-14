import tkinter as tk
import urllib.request
import json

class CountryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Country Info App")
        self.root.geometry("500x400")
        self.root.resizable(False, False)
        self.root.configure(bg="#0a6ed3")

        # START FRAME
        self.start_frame = tk.Frame(root, bg="#0a6ed3")
        self.start_frame.pack(expand=True, fill=tk.BOTH)

        self.start_label = tk.Label(self.start_frame, text="Welcome to Country Info App", font=("Arial", 16), bg="#0a6ed3", fg="#ffda03")
        self.start_label.pack(pady=20)

        self.start_button = tk.Button(self.start_frame, text="Start", font=("Arial", 12), bg="#ffda03", fg="#001d3f", command=self.show_main_screen)
        self.start_button.pack(pady=10)

        self.quit_button = tk.Button(self.start_frame, text="Quit", font=("Arial", 12), bg="#ffda03", fg="#001d3f", command=root.quit)
        self.quit_button.pack(pady=10)

        # MAIN FRAME
        self.main_frame = tk.Frame(root, bg="#0a6ed3")

        # INPUT FRAME
        self.input_frame = tk.Frame(self.main_frame, bg="#0a6ed3")
        self.input_frame.pack(pady=10)

        self.label = tk.Label(self.input_frame, text="Enter country name:", font=("Arial", 12), bg="#ffda03")
        self.label.grid(row=0, column=0, padx=5)

        self.entry = tk.Entry(self.input_frame, width=25, font=("Arial", 12))
        self.entry.grid(row=0, column=1, padx=5)

        self.button = tk.Button(self.input_frame, text="Search", bg="#ffda03", fg="#001d3f",
                                font=("Arial", 11), command=self.search_country)
        self.button.grid(row=0, column=2, padx=5)

        # OUTPUT FRAME
        self.output_frame = tk.Frame(self.main_frame, bg="#0a6ed3")
        self.output_frame.pack(pady=10)

        self.result = tk.Text(self.output_frame, height=12, width=60, font=("Courier", 10))
        self.result.pack(side=tk.LEFT, fill=tk.Y)

        self.scrollbar = tk.Scrollbar(self.output_frame)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.result.config(yscrollcommand=self.scrollbar.set)
        self.scrollbar.config(command=self.result.yview)

        # BACK BUTTON
        self.back_button = tk.Button(self.main_frame, text="Back", font=("Arial", 12), bg="#ffda03", fg="#001d3f", command=self.show_start_screen)
        self.back_button.pack(pady=5)

    # SHOW MAIN SCREEN FUNCTION
    def show_main_screen(self):
        self.start_frame.pack_forget()
        self.main_frame.pack(expand=True, fill=tk.BOTH)

    # SHOW START SCREEN FUNCTION
    def show_start_screen(self):
        self.main_frame.pack_forget()
        self.start_frame.pack(expand=True, fill=tk.BOTH)

    # API FUNCTION
    def fetch_country_data(self, country_name):
        url = f"https://restcountries.com/v3.1/name/{country_name}"
        with urllib.request.urlopen(url) as response:
            data = response.read()
            return json.loads(data)

    # SEARCH FUNCTION
    def search_country(self):
        self.result.delete("1.0", tk.END)
        country_name = self.entry.get().strip()

        if not country_name:
            self.result.insert(tk.END, "Please enter a country name.\n")
            return

        try:
            data = self.fetch_country_data(country_name)
            country = data[0]

            name = country["name"]["common"]
            capital = country.get("capital", ["N/A"])[0]
            population = country.get("population", "N/A")
            region = country.get("region", "N/A")
            subregion = country.get("subregion", "N/A")
            currencies = ", ".join([c for c in country.get("currencies", {}).keys()]) or "N/A"
            languages = ", ".join([l for l in country.get("languages", {}).values()]) or "N/A"
            flag_url = country.get("flags", {}).get("png", "N/A")

            output = (
                f"Country: {name}\n"
                f"Capital: {capital}\n"
                f"Population: {population}\n"
                f"Region: {region}\n"
                f"Subregion: {subregion}\n"
                f"Currencies: {currencies}\n"
                f"Languages: {languages}\n"
                f"Flag URL: {flag_url} (COPY THE LINK)\n"
            )

            self.result.insert(tk.END, output)

        except:
            self.result.insert(tk.END, "Country not found. Please try again.\n")

# RUN THE APP
if __name__ == "__main__":
    root = tk.Tk()
    app = CountryApp(root)
    root.mainloop()