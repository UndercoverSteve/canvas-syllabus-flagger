#imports
#tkinter imports to create GUI
import tkinter as tk

#filedialog used to browse computer folders
#messagebox used for popup messages
from tkinter import filedialog, messagebox

#Needed to work with .csv files
import csv

#Do we need a class?
class urlAppend:
    #Constructor
    def __init__(self, root):
        self.root = root#stores main GUI in class
        self.root.title("Syllabus Scan & Review")
        self.root.geometry("600x400")

        #Empty string for csv file location
        self.csvFil = ""

        #URL Entry box and alignment
        self.urlEnter = tk.Entry(root, width=40)
        self.urlEnter.pack(pady=10)

        #CSV File Selection button and alignment
        tk.Button(
            root,
            text="Choose .csv",
            command=self.selectCsv).pack(pady=10)
        
        #Informs user if file is selected or not,
        #Changes text on GUI to file path once selected
        self.fileLabel = tk.Label(
            root,
            text="No .csv selected"
        )
        self.fileLabel.pack()

        #Generate Button
        tk.Button(
            root,
            text="Generate URLs",
            command=self.generateUrl
        ).pack(pady=15)

        #Label above display area
        tk.Label(
            root,
            text="URLs:"
        ).pack()

        #Creates display area for generated URLs
        self.outputArea = tk.Text(
            root,
            height=30,
            width=100,
            wrap=tk.NONE)#Text wrap, we can make it wrappable later if needed
        self.outputArea.pack(padx=10, pady=10)

        #Implement a scroll bar in case results are too long
        scrollbar = tk.Scrollbar(
            root,
            command=self.outputArea.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.outputArea.config(
            yscrollcommand=scrollbar.set)

    #Here the user can select their own csv if they 
    def selectCsv(self):
        #Opens file selection window
        self.csvFil = filedialog.askopenfilename(
            title="Select .csv",
            filetypes=[("csv Files", "*.csv")])

        #Checks if a .csv file is selected, returns FALSO if not a .csv
        if self.csvFil:
            #Updates "No .csv selected" to path chosen
            self.fileLabel.config(
                text=self.csvFil)

    def generateUrl(self):

        #baseURL is the variable used to store URL to append to
        baseUrl = self.urlEnter.get().strip()
        #Remove anything from output area if present
        self.outputArea.delete("1.0", tk.END)

        #Open the .csv file and get the information
        with open(self.csvFil, "r", newline="") as file:
            #Reads .csv lines
            reader = csv.reader(file)
            for row in reader:
                #Checks if row contains data, if not, then it skipps processing
                if row and row[0].strip():
                    #Strip out any whitespace
                    classId = row[0].strip()
                    classNum = row[1].strip()
                    #Concatenate class ID and number to URL
                    fullUrl = (baseUrl + classId + classNum)
                    #Send full, completed URL to the display area
                    self.outputArea.insert(tk.END, fullUrl + "\n")

# Start GUI main window
root = tk.Tk()
#GUI object creation
app = urlAppend(root)
#Start the program
root.mainloop()
