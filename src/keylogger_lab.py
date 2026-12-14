#!/usr/bin/env python3
"""Laboratório didático de eventos de teclado restrito à própria janela.

Não instala hooks globais, não captura entrada de outros aplicativos e não
envia dados pela rede. O usuário precisa iniciar e encerrar a demonstração.
"""

from __future__ import annotations

import logging
from datetime import datetime, timezone
from pathlib import Path
import tkinter as tk
from tkinter import messagebox


PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = PROJECT_ROOT / "output"
LOG_FILE = OUTPUT_DIR / "key_events.txt"


def format_event(timestamp: str, event_type: str, value: str) -> str:
    """Formata um evento para armazenamento em texto."""
    safe_value = value.replace("\\", "\\\\").replace("\n", "\\n").replace("\r", "\\r")
    return f"{timestamp} | {event_type} | {safe_value}"


def utc_timestamp() -> str:
    """Retorna timestamp UTC em formato ISO-8601."""
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


class KeyboardLab:
    """Interface de demonstração com captura limitada ao widget de texto."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.active = False
        self.event_count = 0

        self.root.title("DIO | Laboratório de eventos de teclado")
        self.root.geometry("720x500")
        self.root.minsize(560, 420)

        self.status = tk.StringVar(value="Status: aguardando início")
        self.counter = tk.StringVar(value="Eventos registrados: 0")

        container = tk.Frame(root, padx=20, pady=18)
        container.pack(fill="both", expand=True)

        tk.Label(
            container,
            text="Laboratório de captura de entrada",
            font=("Arial", 17, "bold"),
        ).pack(anchor="w")

        tk.Label(
            container,
            text=(
                "Demonstração local e consentida. Somente o conteúdo digitado "
                "nesta caixa será registrado."
            ),
            wraplength=660,
            justify="left",
            fg="#444444",
        ).pack(anchor="w", pady=(8, 12))

        warning = (
            "ATENÇÃO: use apenas texto fictício. Não digite senhas, tokens, "
            "dados pessoais ou informações reais. O registro será salvo "
            "localmente em output/key_events.txt."
        )
        tk.Label(
            container,
            text=warning,
            wraplength=660,
            justify="left",
            bg="#fff2cc",
            padx=10,
            pady=10,
        ).pack(fill="x", pady=(0, 14))

        tk.Label(container, text="Campo de entrada para o teste:").pack(anchor="w")
        self.entry = tk.Text(container, height=8, wrap="word", font=("Arial", 12))
        self.entry.pack(fill="both", expand=True, pady=(6, 12))
        self.entry.configure(state="disabled")

        controls = tk.Frame(container)
        controls.pack(fill="x")

        self.start_button = tk.Button(
            controls, text="Iniciar demonstração", command=self.start
        )
        self.start_button.pack(side="left")

        self.stop_button = tk.Button(
            controls,
            text="Encerrar e salvar",
            command=self.stop,
            state="disabled",
        )
        self.stop_button.pack(side="left", padx=8)

        tk.Label(container, textvariable=self.status, fg="#174a7e").pack(
            anchor="w", pady=(12, 2)
        )
        tk.Label(container, textvariable=self.counter).pack(anchor="w")

        self.root.protocol("WM_DELETE_WINDOW", self.close)

    def start(self) -> None:
        """Ativa o registro apenas no widget pertencente a esta janela."""
        if self.active:
            return

        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        self.active = True
        self.event_count = 0
        self.entry.configure(state="normal")
        self.entry.focus_set()

        # O bind é aplicado exclusivamente ao widget Text desta aplicação.
        self.entry.bind("<KeyPress>", self.on_key_press)
        self.start_button.configure(state="disabled")
        self.stop_button.configure(state="normal")
        self.status.set("Status: DEMONSTRAÇÃO ATIVA nesta janela")
        self.counter.set("Eventos registrados: 0")

        self._write_event("SESSION", "started_with_user_action")

    def on_key_press(self, event: tk.Event) -> None:
        """Registra somente o evento entregue pelo widget de teste."""
        if not self.active:
            return

        # Registra teclas especiais por nome e caracteres imprimíveis.
        value = event.char if event.char and event.char.isprintable() else event.keysym
        event_type = "CHAR" if event.char and event.char.isprintable() else "KEY"
        self._write_event(event_type, value)
        self.event_count += 1
        self.counter.set(f"Eventos registrados: {self.event_count}")

    def _write_event(self, event_type: str, value: str) -> None:
        """Acrescenta um evento ao arquivo local, sem transmissão externa."""
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        line = format_event(utc_timestamp(), event_type, value)
        with LOG_FILE.open("a", encoding="utf-8") as log_file:
            log_file.write(line + "\n")

    def stop(self) -> None:
        """Encerra o registro e desabilita o campo."""
        if not self.active:
            return

        self._write_event("SESSION", "stopped_by_user")
        self.active = False
        self.entry.unbind("<KeyPress>")
        self.entry.configure(state="disabled")
        self.start_button.configure(state="normal")
        self.stop_button.configure(state="disabled")
        self.status.set(f"Status: encerrado. Log local: {LOG_FILE.relative_to(PROJECT_ROOT)}")
        messagebox.showinfo(
            "Demonstração encerrada",
            f"Registro salvo localmente em:\n{LOG_FILE}\n\n"
            "Revise e apague o arquivo ao concluir o exercício.",
        )

    def close(self) -> None:
        """Fecha a janela após encerrar corretamente a sessão."""
        if self.active:
            if not messagebox.askyesno(
                "Encerrar laboratório",
                "A demonstração está ativa. Deseja encerrar e fechar?",
            ):
                return
            self.stop()
        self.root.destroy()


def main() -> None:
    root = tk.Tk()
    KeyboardLab(root)
    root.mainloop()


if __name__ == "__main__":
    main()
