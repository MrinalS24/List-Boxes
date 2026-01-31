import tkinter as tk


def add_new_place():
    new_place = new_places_entry.get()
    places_listbox.insert(tk.END, new_place)
    new_places_entry.delete(0, tk.END)


def delete_place():
    #getting indices of selected items
    selected_indices = places_listbox.curselection()
    print(selected_indices)
    for i in selected_indices[::-1]:
        places_listbox.delete(i)
    

def get_list_items():
    list_item = places_listbox.get(0,tk.END)
    print(list_item)


def get_items_on_select(event):
    list_item = places_listbox.get(0,tk.END)
    print(list_item)
    





window = tk.Tk()
window.geometry("800x800")
window.config(bg = "white")
window.title("List Boxes and Scroll Bars")


title_label = tk.Label(window, text = "List of Places to visit: ")
title_label.pack()

places_listbox = tk.Listbox(window, width = 50, height = 20, font = ("Times New Roman", 13), fg = "white", bg = "purple", selectmode = tk.MULTIPLE)
places_listbox.pack(pady = 5)

places_listbox.bind("<<ListboxSelect>>", get_items_on_select)

new_place_label = tk.Label(window, text = "Ener new place to visit")
new_place_label.pack(pady = 1)

new_places_entry = tk.Entry(window, bg = "black", bd = 3, relief = tk.GROOVE)
new_places_entry.pack(pady = 3)

add_button = tk.Button(window, text = "ADD PLACE", bg = "green", fg = "black", command = add_new_place)
add_button.pack(pady = 10)

delete_button = tk.Button(window, text = "Delete Item", bg = "red", fg = "white", command = delete_place)
delete_button.pack()

get_items_button = tk.Button(window, text = "Get List Item", bg = "black", fg = "white", command = get_list_items)
get_items_button.pack(pady = 15)


places_list = ["New York", "Athens", "Singapore", "Maldives", "Tokyo"]

for i in places_list:
    places_listbox.insert(tk.END, i)











window.mainloop()