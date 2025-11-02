import math
import tkinter as tk
from tkinter import ttk, messagebox

class CalculatorApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Engineering calculator (Created By Pedram Ghaderi)")
        self.geometry("450x400")
        self.resizable(False, True)

        self.create_widgets()

    def create_widgets(self):
        self.option_var = tk.IntVar()
        self.sub_option_var = tk.IntVar()

        ttk.Label(self, text="Choose Operation:", font=("Arial", 12)).pack(pady=5)

        ops = [
            ("Logarithm", 1), ("Sin", 2), ("Cos", 3), ("Tan", 4), ("Cot", 5),
            ("Absolute(Ghadre Motlagh)", 6), ("Square Root(Radikal)", 7), ("Power(Tavan)", 8), ("Exponential(exp: Namaii)", 9),
            ("More Shapes", 10)
        ]

        for text, val in ops:
            ttk.Radiobutton(self, text=text, variable=self.option_var, value=val, command=self.refresh_inputs).pack(anchor="w")

        self.input_frame = ttk.Frame(self)
        self.input_frame.pack(pady=10)

        self.inputs = []
        self.result_label = ttk.Label(self, text="", font=("Arial", 12, "bold"))
        self.result_label.pack(pady=10)

        ttk.Button(self, text="Calculate", command=self.calculate).pack(pady=5)

    def clear_inputs(self):
        for widget in self.inputs:
            widget.destroy()
        self.inputs.clear()

    def refresh_inputs(self):
        self.clear_inputs()
        choice = self.option_var.get()
        labels = []

        if choice == 1:
            labels = ["Number", "Log base 10? (y/n)"]
        elif choice in (2,3,4,5,6,7,9):
            labels = ["Number"]
        elif choice == 8:
            labels = ["Base", "Exponent"]
        elif choice == 10:
            self.show_shape_options()
            return

        for lbl in labels:
            frame = ttk.Frame(self.input_frame)
            frame.pack(fill="x", pady=2)
            ttk.Label(frame, text=lbl + ":").pack(side="left")
            entry = ttk.Entry(frame)
            entry.pack(side="left", fill="x", expand=True)
            self.inputs.append(entry)

        self.result_label.config(text="")

    def show_shape_options(self):
        self.clear_inputs()
        shapes = [
            "Circle(Dayere)", "Square(Moraba)", "Rectangle(Mostatil)", "Triangle(mosalas)", "Diamond(Lozi)", "Pyramid(Heram)",
            "Cube(Mokaab)", "Rectangular Cube(Mokaab Mostatil)", "Ball(Kore)", "Trapezoid(Zozanaghe)", "Parallelogram(Motavazi Al Azla)", "Cone(Makhrot)", "Cylinder(Ostovane)"
        ]
        ttk.Label(self.input_frame, text="Choose Shape:").pack(anchor="w")
        self.sub_option_var.set(0)
        for i, shape in enumerate(shapes, 1):
            ttk.Radiobutton(self.input_frame, text=shape, variable=self.sub_option_var, value=i, command=self.refresh_shape_inputs).pack(anchor="w")

    def refresh_shape_inputs(self):
        for widget in self.input_frame.winfo_children():
            if isinstance(widget, ttk.Frame):
                widget.destroy()
        self.inputs.clear()

        shape = self.sub_option_var.get()
        labels_map = {
            1: ["Radius"],
            2: ["Side"],
            3: ["Width", "Height"],
            4: ["Side 1", "Side 2", "Height"],
            5: ["Diagonal 1", "Diagonal 2", "Side"],
            6: ["Base Area", "Height"],
            7: ["Side"],
            8: ["Side 1", "Side 2", "Side 3"],
            9: ["Radius"],
            10: ["Side 1", "Side 2", "Side 3", "Side 4"],
            11: ["Base", "Height"],
            12: ["Radius", "Height"],
            13: ["Radius", "Height"],
        }
        labels = labels_map.get(shape, [])

        for lbl in labels:
            frame = ttk.Frame(self.input_frame)
            frame.pack(fill="x", pady=2)
            ttk.Label(frame, text=lbl + ":").pack(side="left")
            entry = ttk.Entry(frame)
            entry.pack(side="left", fill="x", expand=True)
            self.inputs.append(entry)

        self.result_label.config(text="")

    def calculate(self):
        try:
            choice = self.option_var.get()
            if choice == 0:
                messagebox.showwarning("Warning", "Please select an operation.")
                return

            if choice == 10:
                shape = self.sub_option_var.get()
                if shape == 0:
                    messagebox.showwarning("Warning", "Please select a shape.")
                    return
                vals = [float(e.get()) for e in self.inputs]

                res = self.shape_calculations(shape, vals)
                self.result_label.config(text=res)
                return

            if choice == 1:
                x = float(self.inputs[0].get())
                log10_choice = self.inputs[1].get().strip().lower()
                if log10_choice == 'y':
                    res = f"log10({x}) = {math.log10(x)}"
                else:
                    res = f"log({x}) = {math.log(x)}"
            elif choice == 2:
                x = float(self.inputs[0].get())
                res = f"sin({x}) = {math.sin(x)}"
            elif choice == 3:
                x = float(self.inputs[0].get())
                res = f"cos({x}) = {math.cos(x)}"
            elif choice == 4:
                x = float(self.inputs[0].get())
                res = f"tan({x}) = {math.tan(x)}"
            elif choice == 5:
                x = float(self.inputs[0].get())
                tan_val = math.tan(x)
                if tan_val == 0:
                    res = "Cot undefined (tan(x) = 0)"
                else:
                    res = f"cot({x}) = {1/tan_val}"
            elif choice == 6:
                x = float(self.inputs[0].get())
                res = f"|{x}| = {abs(x)}"
            elif choice == 7:
                x = float(self.inputs[0].get())
                if x < 0:
                    res = "sqrt undefined for negative number"
                else:
                    res = f"sqrt({x}) = {math.sqrt(x)}"
            elif choice == 8:
                x = float(self.inputs[0].get())
                y = float(self.inputs[1].get())
                res = f"{x} ^ {y} = {math.pow(x, y)}"
            elif choice == 9:
                x = float(self.inputs[0].get())
                res = f"exp({x}) = {math.exp(x)}"
            else:
                res = "Invalid option"

            self.result_label.config(text=res)

        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers.")
        except ZeroDivisionError:
            messagebox.showerror("Error", "Division by zero is not allowed.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def shape_calculations(self, shape, vals):
        try:
            if shape == 1:  # Circle
                r = vals[0]
                return f"Perimeter: {2 * math.pi * r}\nArea: {math.pi * r ** 2}"
            elif shape == 2:  # Square
                s = vals[0]
                return f"Perimeter: {4 * s}\nArea: {s ** 2}"
            elif shape == 3:  # Rectangle
                w, h = vals
                return f"Perimeter: {2 * (w + h)}\nArea: {w * h}"
            elif shape == 4:  # Triangle
                x, y, h = vals
                return f"Perimeter: {x + y + h}\nArea: {0.5 * x * h}"
            elif shape == 5:  # Diamond
                d1, d2, s = vals
                return f"Perimeter: {4 * s}\nArea: {(d1 * d2) / 2}"
            elif shape == 6:  # Pyramid
                base_area, height = vals
                return f"Volume: {(base_area * height) / 3}"
            elif shape == 7:  # Cube
                s = vals[0]
                return f"Volume: {s ** 3}"
            elif shape == 8:  # Rectangular Cube
                a, b, c = vals
                return f"Volume: {a * b * c}"
            elif shape == 9:  # Ball
                r = vals[0]
                return f"Surface Area: {4 * math.pi * r ** 2}\nVolume: {(4/3) * math.pi * r ** 3}"
            elif shape == 10:  # Trapezoid
                a, b, h, d = vals
                return f"Area: {((a + b) * h) / 2}\nPerimeter: {a + b + h + d}"
            elif shape == 11:  # Parallelogram
                base, height = vals
                return f"Area: {base * height}"
            elif shape == 12:  # Cone
                r, h = vals
                return f"Volume: {(math.pi * r ** 2 * h) / 3}"
            elif shape == 13:  # Cylinder
                r, h = vals
                return f"Surface Area: {2 * math.pi * r * (r + h)}\nVolume: {math.pi * r ** 2 * h}"
            else:
                return "Invalid shape"
        except Exception as e:
            return f"Error: {e}"

if __name__ == "__main__":
    app = CalculatorApp()
    app.mainloop()
