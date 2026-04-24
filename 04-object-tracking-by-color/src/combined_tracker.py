"""
Color-Based Object Tracker + HSV Calibrator
============================================
A single-window application that combines live HSV color calibration
with real-time object tracking. Adjust sliders to instantly see
tracking results on the camera feed.

Dependencies: pip install opencv-python numpy Pillow
"""

import cv2
import numpy as np
import tkinter as tk
from PIL import Image, ImageTk


class ColorTracker:
    """Single-window color-based object tracker with live HSV calibration."""

    def __init__(self, root):
        self.root = root
        self.root.title("Color Object Tracker")
        self.root.configure(bg="#1e1e2e")
        self.root.resizable(False, False)

        # Camera setup
        self.camera = cv2.VideoCapture(0)
        self.camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

        # HSV default values (green preset)
        self.hsv_vars = {
            "low_h": tk.IntVar(value=36),
            "high_h": tk.IntVar(value=90),
            "low_s": tk.IntVar(value=100),
            "high_s": tk.IntVar(value=255),
            "low_v": tk.IntVar(value=50),
            "high_v": tk.IntVar(value=255),
        }

        self._build_ui()
        self._update_frame()

        # Handle window close
        self.root.protocol("WM_DELETE_WINDOW", self._on_close)

    # ------------------------------------------------------------------ #
    #  UI Construction
    # ------------------------------------------------------------------ #
    def _build_ui(self):
        """Build the complete single-window layout."""

        # ── Main container ──
        main = tk.Frame(self.root, bg="#1e1e2e")
        main.pack(padx=8, pady=8)

        # ── LEFT: Camera feed ──
        left = tk.Frame(main, bg="#1e1e2e")
        left.pack(side=tk.LEFT, padx=(0, 8))

        title = tk.Label(
            left, text="📷  Live Camera Feed", font=("Segoe UI", 11, "bold"),
            fg="#cdd6f4", bg="#1e1e2e",
        )
        title.pack(anchor="w", pady=(0, 4))

        self.camera_label = tk.Label(left, bg="#11111b", relief="flat", bd=0)
        self.camera_label.pack()

        # Direction indicator bar
        self.direction_var = tk.StringVar(value="Waiting...")
        self.dir_label = tk.Label(
            left, textvariable=self.direction_var,
            font=("Segoe UI", 14, "bold"), fg="#a6e3a1", bg="#313244",
            width=40, pady=6,
        )
        self.dir_label.pack(fill=tk.X, pady=(6, 0))

        # ── RIGHT: Controls + Mask ──
        right = tk.Frame(main, bg="#1e1e2e", width=280)
        right.pack(side=tk.LEFT, fill=tk.Y)

        # Presets row
        preset_frame = tk.Frame(right, bg="#1e1e2e")
        preset_frame.pack(fill=tk.X, pady=(0, 6))

        tk.Label(
            preset_frame, text="Quick Presets", font=("Segoe UI", 9),
            fg="#9399b2", bg="#1e1e2e",
        ).pack(side=tk.LEFT, padx=(0, 6))

        for name, color, cmd in [
            ("🔴 Red", "#f38ba8", self._preset_red),
            ("🟢 Green", "#a6e3a1", self._preset_green),
            ("🔵 Blue", "#89b4fa", self._preset_blue),
            ("🟡 Yellow", "#f9e2af", self._preset_yellow),
        ]:
            btn = tk.Button(
                preset_frame, text=name, command=cmd,
                font=("Segoe UI", 8, "bold"), fg="#1e1e2e", bg=color,
                activebackground=color, relief="flat", padx=6, pady=2,
                cursor="hand2",
            )
            btn.pack(side=tk.LEFT, padx=2)

        # Slider definitions: (label, variable_key, max_val, color)
        slider_defs = [
            ("Hue Low",        "low_h",  179, "#f38ba8"),
            ("Hue High",       "high_h", 179, "#f38ba8"),
            ("Saturation Low", "low_s",  255, "#a6e3a1"),
            ("Saturation High","high_s", 255, "#a6e3a1"),
            ("Value Low",      "low_v",  255, "#89b4fa"),
            ("Value High",     "high_v", 255, "#89b4fa"),
        ]

        for label_text, var_key, max_val, color in slider_defs:
            self._make_slider(right, label_text, var_key, max_val, color)

        # HSV readout
        self.hsv_readout = tk.Label(
            right, text="", font=("Consolas", 9),
            fg="#cdd6f4", bg="#313244", anchor="w", padx=8, pady=4,
        )
        self.hsv_readout.pack(fill=tk.X, pady=(8, 6))

        # Mask preview
        tk.Label(
            right, text="Mask Preview", font=("Segoe UI", 10, "bold"),
            fg="#cdd6f4", bg="#1e1e2e",
        ).pack(anchor="w", pady=(4, 2))

        self.mask_label = tk.Label(right, bg="#11111b", relief="flat", bd=0)
        self.mask_label.pack()

    def _make_slider(self, parent, text, var_key, max_val, color):
        """Create a styled HSV slider row."""
        row = tk.Frame(parent, bg="#1e1e2e")
        row.pack(fill=tk.X, pady=1)

        lbl = tk.Label(
            row, text=text, font=("Segoe UI", 9), fg=color, bg="#1e1e2e",
            width=14, anchor="w",
        )
        lbl.pack(side=tk.LEFT)

        slider = tk.Scale(
            row, from_=0, to=max_val, orient=tk.HORIZONTAL,
            variable=self.hsv_vars[var_key], length=180,
            bg="#313244", fg="#cdd6f4", troughcolor="#45475a",
            highlightthickness=0, bd=0, sliderrelief="flat",
            font=("Segoe UI", 8),
        )
        slider.pack(side=tk.LEFT, fill=tk.X, expand=True)

    # ------------------------------------------------------------------ #
    #  Presets
    # ------------------------------------------------------------------ #
    def _preset_red(self):
        vals = {"low_h": 0, "high_h": 10, "low_s": 100, "high_s": 255, "low_v": 80, "high_v": 255}
        for k, v in vals.items():
            self.hsv_vars[k].set(v)

    def _preset_green(self):
        vals = {"low_h": 36, "high_h": 90, "low_s": 100, "high_s": 255, "low_v": 50, "high_v": 255}
        for k, v in vals.items():
            self.hsv_vars[k].set(v)

    def _preset_blue(self):
        vals = {"low_h": 90, "high_h": 130, "low_s": 100, "high_s": 255, "low_v": 75, "high_v": 255}
        for k, v in vals.items():
            self.hsv_vars[k].set(v)

    def _preset_yellow(self):
        vals = {"low_h": 20, "high_h": 35, "low_s": 100, "high_s": 255, "low_v": 100, "high_v": 255}
        for k, v in vals.items():
            self.hsv_vars[k].set(v)

    # ------------------------------------------------------------------ #
    #  Core Tracking Loop
    # ------------------------------------------------------------------ #
    def _update_frame(self):
        """Main loop: capture → process → display. Runs ~30 FPS via after()."""
        grabbed, frame = self.camera.read()

        if not grabbed or frame is None:
            self.root.after(30, self._update_frame)
            return

        # Resize camera feed
        frame = cv2.resize(frame, (520, 390))

        # Blur + HSV conversion
        blurred = cv2.GaussianBlur(frame, (11, 11), 0)
        hsv = cv2.cvtColor(blurred, cv2.COLOR_BGR2HSV)

        # Read slider values
        l_h = self.hsv_vars["low_h"].get()
        h_h = self.hsv_vars["high_h"].get()
        l_s = self.hsv_vars["low_s"].get()
        h_s = self.hsv_vars["high_s"].get()
        l_v = self.hsv_vars["low_v"].get()
        h_v = self.hsv_vars["high_v"].get()

        lower = np.array([l_h, l_s, l_v])
        upper = np.array([h_h, h_s, h_v])

        # Create and clean mask
        mask = cv2.inRange(hsv, lower, upper)
        mask = cv2.erode(mask, None, iterations=2)
        mask = cv2.dilate(mask, None, iterations=2)

        # Find contours and track
        action = "No Object Detected"
        action_color = "#9399b2"

        cnts = cv2.findContours(mask.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[-2]

        if len(cnts) > 0:
            c = max(cnts, key=cv2.contourArea)
            ((x, y), radius) = cv2.minEnclosingCircle(c)
            M = cv2.moments(c)

            if M["m00"] != 0 and radius > 10:
                center = (int(M["m10"] / M["m00"]), int(M["m01"] / M["m00"]))
                w = frame.shape[1]

                # Draw tracking visuals
                cv2.circle(frame, (int(x), int(y)), int(radius), (0, 255, 255), 2)
                cv2.circle(frame, center, 5, (0, 0, 255), -1)

                # Draw crosshair lines
                cv2.line(frame, (center[0] - 15, center[1]), (center[0] + 15, center[1]), (255, 255, 255), 1)
                cv2.line(frame, (center[0], center[1] - 15), (center[0], center[1] + 15), (255, 255, 255), 1)

                # Determine direction
                if radius > 150:
                    action = "⛔  STOP — Too Close!"
                    action_color = "#f38ba8"
                elif center[0] < w * 0.3:
                    action = "👉  Move RIGHT"
                    action_color = "#89b4fa"
                elif center[0] > w * 0.7:
                    action = "👈  Move LEFT"
                    action_color = "#f9e2af"
                else:
                    action = "⬆️  Move FORWARD"
                    action_color = "#a6e3a1"

                # Overlay text on frame
                cv2.putText(frame, f"R: {int(radius)}", (int(x) + int(radius) + 8, int(y)),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1)

        # Update direction bar
        self.direction_var.set(action)
        self.dir_label.config(fg=action_color)

        # Update HSV readout
        self.hsv_readout.config(
            text=f"Low [{l_h}, {l_s}, {l_v}]   High [{h_h}, {h_s}, {h_v}]"
        )

        # Convert frame BGR → RGB → Tkinter image
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img = ImageTk.PhotoImage(Image.fromarray(rgb))
        self.camera_label.config(image=img)
        self.camera_label.image = img  # prevent garbage collection

        # Convert mask to Tkinter image (resized smaller for preview)
        mask_small = cv2.resize(mask, (260, 195))
        mask_rgb = cv2.cvtColor(mask_small, cv2.COLOR_GRAY2RGB)
        mask_img = ImageTk.PhotoImage(Image.fromarray(mask_rgb))
        self.mask_label.config(image=mask_img)
        self.mask_label.image = mask_img

        # Schedule next frame (~33ms ≈ 30 FPS)
        self.root.after(33, self._update_frame)

    # ------------------------------------------------------------------ #
    #  Cleanup
    # ------------------------------------------------------------------ #
    def _on_close(self):
        """Release camera and destroy window."""
        self.camera.release()
        self.root.destroy()


# ====================================================================== #
#  Entry Point
# ====================================================================== #
if __name__ == "__main__":
    root = tk.Tk()
    app = ColorTracker(root)
    root.mainloop()
