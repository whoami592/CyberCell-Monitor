import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import psutil
import time
import threading
import datetime
import platform

class CyberCellMonitor:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("CyberCell-Monitor v1.0 - Coded by Mr. Sabaz Ali Khan")
        self.root.geometry("1280x780")
        self.root.configure(bg="#0a0a0a")
        self.root.resizable(True, True)
        
        # Custom Style
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TNotebook", background="#0a0a0a")
        style.configure("TNotebook.Tab", background="#111111", foreground="#00ff41", 
                       padding=[12, 8], font=("Courier", 11, "bold"))
        style.map("TNotebook.Tab", background=[("selected", "#00ff41")], 
                 foreground=[("selected", "#000000")])
        
        self.is_monitoring = True
        
        # Title Bar
        title_frame = tk.Frame(self.root, bg="#000000", height=80)
        title_frame.pack(fill="x")
        title_frame.pack_propagate(False)
        
        tk.Label(title_frame, text="CYBERCELL", font=("Courier", 28, "bold"), 
                fg="#00ff41", bg="#000000").pack(side="left", padx=30, pady=10)
        tk.Label(title_frame, text="MONITOR", font=("Courier", 28, "bold"), 
                fg="#00ff88", bg="#000000").pack(side="left", pady=10)
        
        tk.Label(title_frame, text="v1.0 | Mr. Sabaz Ali Khan", 
                font=("Courier", 12), fg="#00ff41", bg="#000000").pack(side="right", padx=30)
        
        # Threat Level
        self.threat_var = tk.StringVar(value="THREAT LEVEL: LOW")
        self.threat_label = tk.Label(title_frame, textvariable=self.threat_var, 
                                   font=("Courier", 14, "bold"), fg="#00ff41", bg="#000000")
        self.threat_label.pack(side="right", padx=40)
        
        # Tabs
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=15, pady=10)
        
        self.dashboard = tk.Frame(self.notebook, bg="#111111")
        self.process_tab = tk.Frame(self.notebook, bg="#111111")
        self.network_tab = tk.Frame(self.notebook, bg="#111111")
        self.alert_tab = tk.Frame(self.notebook, bg="#111111")
        self.about_tab = tk.Frame(self.notebook, bg="#111111")
        
        self.notebook.add(self.dashboard, text="  DASHBOARD  ")
        self.notebook.add(self.process_tab, text="  PROCESSES  ")
        self.notebook.add(self.network_tab, text="  NETWORK  ")
        self.notebook.add(self.alert_tab, text="  ALERT LOG  ")
        self.notebook.add(self.about_tab, text="  ABOUT  ")
        
        self.build_dashboard()
        self.build_processes()
        self.build_network()
        self.build_alerts()
        self.build_about()
        
        # Status Bar
        self.status_bar = tk.Label(self.root, 
            text=f"● CONNECTED TO MATRIX | Monitoring Active | {platform.system()}",
            bg="#000000", fg="#00ff41", anchor="w", font=("Courier", 10))
        self.status_bar.pack(side="bottom", fill="x", ipady=8)
        
        # Start Monitoring
        self.monitor_thread = threading.Thread(target=self.monitor_loop, daemon=True)
        self.monitor_thread.start()
        
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.root.mainloop()
    
    def build_dashboard(self):
        # CPU
        tk.Label(self.dashboard, text="CPU USAGE", font=("Courier", 16, "bold"), 
                bg="#111111", fg="#00ff41").grid(row=0, column=0, padx=40, pady=20, sticky="w")
        self.cpu_bar = ttk.Progressbar(self.dashboard, length=450, mode="determinate")
        self.cpu_bar.grid(row=0, column=1, padx=20)
        self.cpu_label = tk.Label(self.dashboard, text="0%", font=("Courier", 24, "bold"), 
                                bg="#111111", fg="#00ff88")
        self.cpu_label.grid(row=0, column=2, padx=20)
        
        # RAM
        tk.Label(self.dashboard, text="RAM USAGE", font=("Courier", 16, "bold"), 
                bg="#111111", fg="#00ff41").grid(row=1, column=0, padx=40, pady=20, sticky="w")
        self.ram_bar = ttk.Progressbar(self.dashboard, length=450, mode="determinate")
        self.ram_bar.grid(row=1, column=1, padx=20)
        self.ram_label = tk.Label(self.dashboard, text="0%", font=("Courier", 24, "bold"), 
                                bg="#111111", fg="#00ff88")
        self.ram_label.grid(row=1, column=2, padx=20)
        
        # Disk
        tk.Label(self.dashboard, text="DISK USAGE", font=("Courier", 16, "bold"), 
                bg="#111111", fg="#00ff41").grid(row=2, column=0, padx=40, pady=20, sticky="w")
        self.disk_bar = ttk.Progressbar(self.dashboard, length=450, mode="determinate")
        self.disk_bar.grid(row=2, column=1, padx=20)
        self.disk_label = tk.Label(self.dashboard, text="0%", font=("Courier", 24, "bold"), 
                                bg="#111111", fg="#00ff88")
        self.disk_label.grid(row=2, column=2, padx=20)
        
        # Activity
        tk.Label(self.dashboard, text="CYBERCELL ACTIVITY", font=("Courier", 16, "bold"), 
                bg="#111111", fg="#00ff41").grid(row=3, column=0, padx=40, pady=30, sticky="w")
        self.cell_canvas = tk.Canvas(self.dashboard, width=520, height=90, bg="#000000", 
                                   highlightthickness=2, highlightbackground="#00ff41")
        self.cell_canvas.grid(row=3, column=1, columnspan=2, pady=10)
    
    def build_processes(self):
        tk.Label(self.process_tab, text="TOP PROCESSES (Live)", font=("Courier", 14, "bold"), 
                bg="#111111", fg="#00ff41").pack(pady=10)
        
        cols = ("PID", "Name", "CPU%", "Memory%")
        self.process_tree = ttk.Treeview(self.process_tab, columns=cols, show="headings", height=18)
        
        for col in cols:
            self.process_tree.heading(col, text=col)
            self.process_tree.column(col, width=200, anchor="center")
        
        self.process_tree.pack(fill="both", expand=True, padx=20, pady=10)
    
    def build_network(self):
        frame = tk.Frame(self.network_tab, bg="#111111")
        frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        self.net_sent = tk.StringVar(value="Sent: 0 MB")
        self.net_recv = tk.StringVar(value="Received: 0 MB")
        
        tk.Label(frame, textvariable=self.net_sent, font=("Courier", 14), bg="#111111", fg="#00ff88").grid(row=0, column=0, sticky="w", padx=30, pady=8)
        tk.Label(frame, textvariable=self.net_recv, font=("Courier", 14), bg="#111111", fg="#00ff88").grid(row=0, column=1, sticky="w", padx=30, pady=8)
        
        tk.Label(frame, text="ACTIVE CONNECTIONS", font=("Courier", 14, "bold"), 
                bg="#111111", fg="#00ff41").grid(row=1, column=0, columnspan=2, pady=15, sticky="w", padx=30)
        
        cols = ("Protocol", "Local Address", "Remote Address", "Status")
        self.conn_tree = ttk.Treeview(frame, columns=cols, show="headings", height=15)
        for col in cols:
            self.conn_tree.heading(col, text=col)
            self.conn_tree.column(col, width=220, anchor="center")
        self.conn_tree.grid(row=2, column=0, columnspan=2, sticky="nsew", padx=30)
    
    def build_alerts(self):
        tk.Label(self.alert_tab, text="THREAT ALERT LOG", font=("Courier", 16, "bold"), 
                bg="#111111", fg="#ff3366").pack(pady=15)
        
        self.alert_log = scrolledtext.ScrolledText(self.alert_tab, height=25, bg="#000000", 
                                                 fg="#ff3366", font=("Courier", 11))
        self.alert_log.pack(fill="both", expand=True, padx=25, pady=10)
        
        tk.Button(self.alert_tab, text="CLEAR LOG", command=self.clear_alerts, 
                 bg="#220000", fg="#ff3366", font=("Courier", 11, "bold")).pack(pady=10)
    
    def build_about(self):
        text = """
        CYBERCELL-MONITOR v1.0
        ======================
        
        Real-time Cybersecurity Monitoring Tool
        
        Features:
        • Live CPU, RAM, Disk Monitoring
        • Process Explorer
        • Network Connections
        • Threat Level Detection
        • Dark Matrix GUI Theme
        
        Developed by: Mr. Sabaz Ali Khan
        Location: Mardan, Khyber Pakhtunkhwa, Pakistan
        
        Thank you for using CyberCell-Monitor!
        """
        tk.Label(self.about_tab, text=text, justify="left", bg="#111111", fg="#00ff41", 
                font=("Courier", 13)).pack(padx=50, pady=60)
    
    def update_dashboard(self):
        try:
            cpu = psutil.cpu_percent(interval=0.5)
            ram = psutil.virtual_memory().percent
            disk = psutil.disk_usage('/').percent
            
            self.cpu_bar["value"] = cpu
            self.ram_bar["value"] = ram
            self.disk_bar["value"] = disk
            
            self.cpu_label.config(text=f"{cpu:.1f}%")
            self.ram_label.config(text=f"{ram:.1f}%")
            self.disk_label.config(text=f"{disk:.1f}%")
            
            # Threat Level
            if cpu > 85 or ram > 90:
                self.threat_var.set("THREAT LEVEL: HIGH")
                self.threat_label.config(fg="#ff0044")
                self.log_alert("HIGH SYSTEM LOAD DETECTED!")
            elif cpu > 70 or ram > 75:
                self.threat_var.set("THREAT LEVEL: MEDIUM")
                self.threat_label.config(fg="#ffaa00")
            else:
                self.threat_var.set("THREAT LEVEL: LOW")
                self.threat_label.config(fg="#00ff41")
            
            self.animate_cells()
        except:
            pass
    
    def animate_cells(self):
        self.cell_canvas.delete("all")
        for i in range(8):
            x = 40 + i * 55
            self.cell_canvas.create_rectangle(x, 20, x+35, 65, outline="#00ff41", width=3, fill="#001a00")
            self.cell_canvas.create_text(x+17, 42, text="◉", fill="#00ff88", font=("Courier", 20))
    
    def update_processes(self):
        for item in self.process_tree.get_children():
            self.process_tree.delete(item)
        
        processes = []
        for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
            try:
                info = proc.info
                processes.append((
                    info['pid'],
                    info['name'][:28],
                    round(info['cpu_percent'], 1),
                    round(info['memory_percent'], 1)
                ))
            except:
                pass
        
        processes.sort(key=lambda x: x[2], reverse=True)
        
        for p in processes[:30]:
            self.process_tree.insert("", "end", values=p)
    
    def update_network(self):
        try:
            io = psutil.net_io_counters()
            self.net_sent.set(f"Sent: {io.bytes_sent / (1024*1024):.2f} MB")
            self.net_recv.set(f"Received: {io.bytes_recv / (1024*1024):.2f} MB")
            
            for item in self.conn_tree.get_children():
                self.conn_tree.delete(item)
            
            for conn in psutil.net_connections(kind='inet'):
                try:
                    laddr = f"{conn.laddr.ip}:{conn.laddr.port}" if conn.laddr else "-"
                    raddr = f"{conn.raddr.ip}:{conn.raddr.port}" if conn.raddr else "-"
                    self.conn_tree.insert("", "end", values=(conn.type, laddr, raddr, conn.status))
                except:
                    pass
        except:
            pass
    
    def log_alert(self, message):
        timestamp = datetime.datetime.now().strftime("%H:%M:%S")
        self.alert_log.insert(tk.END, f"[{timestamp}] ⚠ {message}\n")
        self.alert_log.see(tk.END)
    
    def clear_alerts(self):
        self.alert_log.delete(1.0, tk.END)
    
    def monitor_loop(self):
        while self.is_monitoring:
            self.update_dashboard()
            self.update_processes()
            self.update_network()
            time.sleep(2)
    
    def on_closing(self):
        self.is_monitoring = False
        if messagebox.askokcancel("Exit", "Close CyberCell-Monitor?"):
            self.root.destroy()


if __name__ == "__main__":
    print("🚀 Starting CyberCell-Monitor by Mr. Sabaz Ali Khan...")
    print("GUI Mode Activated")
    CyberCellMonitor()