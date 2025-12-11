import tkinter as tk 
from tkinter import messagebox as mb

class layout :
   def __init__(self,look):
       self.look=look
       self.look.geometry('800x700')
       self.tasks=[]
       self.width()
   def width(self) :
       title=tk.Label(self.look,text="To Do List",font=("Arial", 18, "bold"),
                      fg="blue", bg="lightgray",padx=10,pady=5, borderwidth=2 ) 
       title.pack()
    #  title.place(x=700,y=0)
      
       type_box=tk.Frame(self.look,width=366, height=60, bg="lightblue")
       type_box.pack(pady=10)

       self.entry = tk.Entry(type_box, width=30, font=("Arial", 12))
       self.entry.place(x=10,y=10)

       b_add=tk.Button(type_box,text="ADD TASK",command=self.add_task,fg="black",bg='lightgreen')
       b_add.place(x=300,y=10)

       list = tk.Frame(self.look)
       list.pack(pady=10)
       scrollbar = tk.Scrollbar(list)
       scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
       self.task_listbox = tk.Listbox(list, width=50, height=30,font=("Arial", 11), yscrollcommand=scrollbar.set)
       self.task_listbox.pack(side=tk.LEFT, fill=tk.BOTH)
       scrollbar.config(command=self.task_listbox.yview)

       button_frame = tk.Frame(self.look)
       button_frame.pack(pady=10)

       complete_button = tk.Button(button_frame, text="Mark Complete", command=self.mark_complete,bg="lightgreen", font=("Arial", 10))
       complete_button.pack(side=tk.LEFT, padx=5)

       delete_button = tk.Button(button_frame, text="Delete Task",command=self.delete_task,bg="salmon", font=("Arial", 10))
       delete_button.pack(side=tk.LEFT, padx=5)

       clear_button = tk.Button(button_frame, text="Clear All",  command=self.clear_all, bg="orange", font=("Arial", 10))
       clear_button.pack(side=tk.LEFT, padx=5)
       
       self.look.bind('<Return>', lambda event: self.add_task())


   def add_task(self):
            task = self.entry.get().strip()
            if task :                                        #................
               self.tasks.append(task)
               self.task_listbox.insert(tk.END, task)
               self.entry.delete(0, tk.END)

            else:
                mb.showwarning("Warning", "Please enter a task!")

   def  delete_task (self):
           
           selected_index = self.task_listbox.curselection()[0]
           if selected_index :
               self.task_listbox.delete(selected_index)
               mb.showinfo("deleted SUCSESFULLY","TASK DELETED")
               del self.tasks[selected_index]

           else :   
               mb.showerror("oops","slect the item to delete")

   def  mark_complete(self):
              selected_index = self.task_listbox.curselection()[0]
              task = self.task_listbox.get(selected_index) 
              if task.endswith("✓") :
                  mb.showinfo("done","already mark bro")

              else :
                  self.tasks[selected_index]= task +"✓"
                  self.task_listbox.delete(selected_index)
                  self.task_listbox.insert(selected_index,task +"✓")

   def clear_all(self):
            ans=mb.askyesno("Confirm", "Delete ALL task?")
            if ans== True:
                self.task_listbox.delete(0, tk.END)
                self.tasks.clear()
            

       

look=tk.Tk()

l=layout(look)

look.mainloop()
