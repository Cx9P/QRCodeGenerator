from tkinter import *
import pyqrcode
import png
from PIL import ImageTk,Image

def generateQRCode():
    #ดึงข้อมูลมาสร้าง QR Code
    link_name = name_entry.get()
    link=link_entry.get()
    file_name=link_name+".png"
    #สร้าง QR Code
    url=pyqrcode.create(link)
    url.png(file_name, scale=5)
    #แสดงภาพคิวอาร์โค้ด
    image = ImageTk.PhotoImage(Image.open(file_name))
    image_label=Label(image=image)
    image_label.image = image
    canvas.create_window(200, 370, window=image_label)

#สร้างหน้าต่างโปรแกรม
root=Tk()
root.title("QRCode Generator")
canvas=Canvas(root, width=400, height=500, bg="lightblue")
canvas.pack()

#ชื่อโปรแกรม
app_label=Label(root, text="QRCode Generator", font=("Arial", 24, "bold"), bg="lightblue")
canvas.create_window(200, 50, window=app_label)

#ระบุชื่อและลิงค์
name_lebel=Label(root, text="ชื่อไฟล์คิวอาร์โค้ด", bg="lightblue")
canvas.create_window(200,100, window=name_lebel)

link_label=Label(root, text="URL", bg="lightblue")
canvas.create_window(200,160, window=link_label)

#สร้างTextBox
name_entry=Entry(root)
canvas.create_window(200,120, window=name_entry)

link_entry=Entry(root)
canvas.create_window(200,180, window=link_entry)

#ปุ่มสร้างคิวอาร์โค้ด
button=Button(root, text="สร้างคิวอาร์โค้ด", command=generateQRCode)
canvas.create_window(200, 230, window=button)
root.mainloop()
