import tkinter as tk
import random
import winsound

class MusicBubbles:
    def __init__(self, root):
        self.root = root
        self.root.title("Музыкальные пузыри")
        
        self.canvas = tk.Canvas(root, width=500, height=500, bg='midnight blue')
        self.canvas.pack()
        
        self.notes = [262, 294, 330, 349, 392, 440, 494, 523]  
        self.colors = ['red', 'orange', 'yellow', 'green', 'cyan', 'blue', 'violet', 'pink']
        
        self.bubbles = []
        self.create_bubbles()
        
        self.canvas.bind("<Button-1>", self.pop_bubble)
        
        
        self.label = tk.Label(root, text="Кликайте на пузыри для звуков!", 
                             font=('Arial', 12), fg='white', bg='midnight blue')
        self.label.pack()
    
    def create_bubbles(self):
        for i in range(8):
            x = 50 + i * 60
            y = 250
            radius = 25
            bubble = self.canvas.create_oval(x-radius, y-radius, 
                                            x+radius, y+radius, 
                                            fill=self.colors[i], 
                                            outline='white', width=2)
            self.bubbles.append(bubble)
            
            
            note_names = ['До', 'Ре', 'Ми', 'Фа', 'Соль', 'Ля', 'Си', 'До2']
            self.canvas.create_text(x, y, text=note_names[i], 
                                   font=('Arial', 10, 'bold'))
    
    def pop_bubble(self, event):
        for i, bubble in enumerate(self.bubbles):
            coords = self.canvas.coords(bubble)
            if coords[0] < event.x < coords[2] and coords[1] < event.y < coords[3]:
                #воспроизведение звука
                winsound.Beep(self.notes[i], 300)
                
                #анимация
                self.canvas.itemconfig(bubble, fill='white')
                self.root.after(100, lambda b=bubble, c=self.colors[i]: 
                              self.canvas.itemconfig(b, fill=c))
                
                #волны
                self.create_ripple(coords[0]+25, coords[1]+25)
                break
    
    def create_ripple(self, x, y):
        for r in range(5, 40, 5):
            ripple = self.canvas.create_oval(x-r, y-r, x+r, y+r, 
                                           outline='cyan', width=1)
            self.root.after(r*10, self.canvas.delete, ripple)

root = tk.Tk()
game = MusicBubbles(root)
root.mainloop()

