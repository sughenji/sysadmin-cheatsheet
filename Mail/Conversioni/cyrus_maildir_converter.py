#!/usr/bin/env python3
"""
Converte mailbox Cyrus in formato Maildir (con supporto ricorsivo completo)
Gestisce INBOX e tutte le sottocartelle annidate a qualsiasi livello
"""

import os
import sys
import shutil
import time
import re

def create_maildir_structure(maildir_path):
    """Crea la struttura base di un Maildir"""
    for subdir in ['cur', 'new', 'tmp']:
        os.makedirs(os.path.join(maildir_path, subdir), exist_ok=True)

def is_cyrus_message(filename):
    """Verifica se un file è un messaggio Cyrus (numero seguito da punto)"""
    return re.match(r'^\d+\.$', filename) is not None

def convert_folder(cyrus_folder, maildir_folder, folder_name="INBOX"):
    """Converte una singola cartella Cyrus in Maildir"""
    
    # Crea struttura Maildir per questa cartella
    create_maildir_structure(maildir_folder)
    
    converted_count = 0
    
    # Processa tutti i file nella cartella
    try:
        for filename in os.listdir(cyrus_folder):
            filepath = os.path.join(cyrus_folder, filename)
            
            # Salta directory
            if os.path.isdir(filepath):
                continue
            
            # Salta file di sistema Cyrus
            if filename.startswith('cyrus.'):
                continue
            
            # Processa solo i file messaggio
            if is_cyrus_message(filename):
                # Genera nome file Maildir univoco
                timestamp = int(time.time() * 1000000)  # microsecondi per unicità
                pid = os.getpid()
                unique = f"{timestamp}.{pid}.{converted_count}"
                hostname = os.uname().nodename
                
                # Nome file Maildir: usa 'cur' e marca come visto (flag S)
                maildir_filename = f"{unique}.{hostname}:2,S"
                dest_path = os.path.join(maildir_folder, 'cur', maildir_filename)
                
                # Copia il messaggio
                shutil.copy2(filepath, dest_path)
                converted_count += 1
                
                # Breve pausa per garantire unicità timestamp
                if converted_count % 100 == 0:
                    time.sleep(0.001)
                    print(f"  {converted_count} messaggi...", end='\r')
                
    except Exception as e:
        print(f"ERRORE in {folder_name}: {e}", file=sys.stderr)
        return 0
    
    return converted_count

def process_folder_recursive(cyrus_path, maildir_base, parent_path=""):
    """
    Processa ricorsivamente una cartella Cyrus e tutte le sue sottocartelle.
    
    Args:
        cyrus_path: Percorso della cartella Cyrus corrente
        maildir_base: Directory base del Maildir
        parent_path: Percorso gerarchia cartelle (per Maildir)
    
    Returns:
        Numero totale di messaggi convertiti
    """
    total_converted = 0
    
    # Determina il percorso Maildir per questa cartella
    if parent_path:
        # Sottocartella: .Parent.Child in Maildir
        maildir_folder = os.path.join(maildir_base, f".{parent_path}")
    else:
        # INBOX
        maildir_folder = maildir_base
    
    # Nome leggibile per il log
    display_name = parent_path if parent_path else "INBOX"
    
    # Converti i messaggi in questa cartella
    print(f"Conversione {display_name}...", end=' ')
    count = convert_folder(cyrus_path, maildir_folder, display_name)
    print(f"{count} messaggi")
    total_converted += count
    
    # Processa ricorsivamente le sottocartelle
    try:
        for item in os.listdir(cyrus_path):
            item_path = os.path.join(cyrus_path, item)
            
            # Processa solo le directory (sottocartelle)
            if os.path.isdir(item_path):
                # Costruisci il percorso gerarchico per Maildir
                if parent_path:
                    new_parent_path = f"{parent_path}.{item}"
                else:
                    new_parent_path = item
                
                # Chiamata ricorsiva
                subfolder_count = process_folder_recursive(
                    item_path, 
                    maildir_base, 
                    new_parent_path
                )
                total_converted += subfolder_count
                
    except Exception as e:
        print(f"ERRORE nella scansione delle sottocartelle di {display_name}: {e}", file=sys.stderr)
    
    return total_converted

def convert_cyrus_to_maildir(cyrus_base, maildir_base):
    """Converte l'intera struttura Cyrus in Maildir (ricorsiva)"""
    
    print(f"Conversione RICORSIVA da: {cyrus_base}")
    print(f"                      a: {maildir_base}\n")
    
    # Processa ricorsivamente partendo dalla root
    total_converted = process_folder_recursive(cyrus_base, maildir_base)
    
    print(f"\n✓ Conversione completata: {total_converted} messaggi totali convertiti")
    return total_converted

def main():
    if len(sys.argv) != 3:
        print("Uso: python3 cyrus-to-maildir.py <directory_cyrus> <directory_maildir>")
        print("\nEsempio:")
        print("  python3 cyrus-to-maildir.py /home/sugo/isazi/isazi /home/sugo/Maildir")
        print("\nNOTA: Lo script gestisce automaticamente tutte le sottocartelle annidate.")
        sys.exit(1)
    
    cyrus_dir = sys.argv[1]
    maildir_dir = sys.argv[2]
    
    # Verifica che la directory Cyrus esista
    if not os.path.isdir(cyrus_dir):
        print(f"ERRORE: Directory Cyrus non trovata: {cyrus_dir}", file=sys.stderr)
        sys.exit(1)
    
    # Verifica che la directory Maildir non esista già (sicurezza)
    if os.path.exists(maildir_dir):
        risposta = input(f"ATTENZIONE: {maildir_dir} esiste già. Continuare? (s/n): ")
        if risposta.lower() != 's':
            print("Operazione annullata.")
            sys.exit(0)
    
    # Esegui la conversione
    try:
        start_time = time.time()
        convert_cyrus_to_maildir(cyrus_dir, maildir_dir)
        elapsed = time.time() - start_time
        print(f"Tempo impiegato: {elapsed:.1f} secondi")
    except KeyboardInterrupt:
        print("\n\nOperazione interrotta dall'utente.")
        sys.exit(1)
    except Exception as e:
        print(f"\nERRORE FATALE: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()