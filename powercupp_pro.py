#!/usr/bin/env python3
"""
POWER CUPP PRO - Générateur de Mots de Passe Intelligents CORRIGÉ
"""

import os
import sys
import random
import string
from datetime import datetime

class PowerCuppPro:
    def __init__(self):
        self.special_chars = "!@#$%^&*()_+-=[]{}|;:,.<>?"
        self.complex_passwords = set()
        
        # Couleurs
        self.RED = '\033[91m'
        self.GREEN = '\033[92m'
        self.YELLOW = '\033[93m'
        self.BLUE = '\033[94m'
        self.PURPLE = '\033[95m'
        self.CYAN = '\033[96m'
        self.BOLD = '\033[1m'
        self.END = '\033[0m'
        
    def print_banner(self):
        banner = f"""
{self.PURPLE}{self.BOLD}
╔══════════════════════════════════════════════════════════════════╗
║                    POWER CUPP PRO v3.0                           ║
║         Advanced Password Profiler with Smart Complexity         ║
║          Strict: 8+ chars, Upper/Lower/Digit/Special            ║
╚══════════════════════════════════════════════════════════════════╝
{self.END}
{self.CYAN}Specialized for: Password policies requiring 4 character types{self.END}
"""
        print(banner)
    
    def get_user_info_interactive(self):
        """Collecte interactivement les informations"""
        print(f"{self.YELLOW}[📝] COLLECTE D'INFORMATIONS")
        print("[ℹ]  Plus vous donnez d'infos, plus les mots de passe seront pertinents\n")
        
        info = {}
        
        # Informations de base
        info['prenom'] = input(f"{self.BLUE}> Prénom: {self.END}").strip()
        info['nom'] = input(f"{self.BLUE}> Nom: {self.END}").strip()
        info['pseudo'] = input(f"{self.BLUE}> Surnom/Pseudo: {self.END}").strip()
        
        # Date de naissance
        print(f"{self.CYAN}→ Date de naissance (format: JJMMAAAA){self.END}")
        info['naissance'] = input(f"{self.BLUE}> Date (ex: 26062001): {self.END}").strip()
        
        # Famille
        info['conjoint'] = input(f"{self.BLUE}> Nom du conjoint: {self.END}").strip()
        info['pseudo_conjoint'] = input(f"{self.BLUE}> Surnom du conjoint: {self.END}").strip()
        
        # Enfants
        info['enfant'] = input(f"{self.BLUE}> Nom de l'enfant: {self.END}").strip()
        info['pseudo_enfant'] = input(f"{self.BLUE}> Surnom de l'enfant: {self.END}").strip()
        
        # Animal
        info['animal'] = input(f"{self.BLUE}> Nom de l'animal: {self.END}").strip()
        
        # Travail
        info['entreprise'] = input(f"{self.BLUE}> Entreprise/Société: {self.END}").strip()
        info['poste'] = input(f"{self.BLUE}> Poste/Métier: {self.END}").strip()
        
        # Contact
        info['email'] = input(f"{self.BLUE}> Email: {self.END}").strip()
        info['telephone'] = input(f"{self.BLUE}> Téléphone (sans espaces): {self.END}").strip()
        
        # Informations additionnelles
        print(f"\n{self.CYAN}[➕] INFORMATIONS SUPPLEMENTAIRES{self.END}")
        
        # Mots-clés importants
        if input(f"{self.BLUE}> Ajouter des mots-clés? (o/N): {self.END}").lower() == 'o':
            mots = input(f"{self.BLUE}> Mots-clés (séparés par virgule): {self.END}").strip()
            info['mots_cles'] = [m.strip() for m in mots.split(',') if m.strip()]
        else:
            info['mots_cles'] = []
        
        # Sports/Hobbies
        info['sport'] = input(f"{self.BLUE}> Sport favori: {self.END}").strip()
        info['hobby'] = input(f"{self.BLUE}> Passe-temps/Hobby: {self.END}").strip()
        
        # Ville/Adresse
        info['ville'] = input(f"{self.BLUE}> Ville: {self.END}").strip()
        info['rue'] = input(f"{self.BLUE}> Rue/Quartier: {self.END}").strip()
        
        # Équipe/Club
        info['equipe'] = input(f"{self.BLUE}> Équipe sportive favorite: {self.END}").strip()
        
        # Musique/Artiste
        info['artiste'] = input(f"{self.BLUE}> Artiste/Groupe préféré: {self.END}").strip()
        
        return info
    
    def validate_complexity(self, password):
        """Valide si le mot de passe respecte les règles"""
        if len(password) < 8:
            return False
        
        has_upper = any(c.isupper() for c in password)
        has_lower = any(c.islower() for c in password)
        has_digit = any(c.isdigit() for c in password)
        has_special = any(c in self.special_chars for c in password)
        
        return has_upper and has_lower and has_digit and has_special
    
    def enforce_complexity(self, base_password):
        """Force la complexité sur un mot de passe de base"""
        if self.validate_complexity(base_password):
            return base_password
        
        pwd = base_password
        
        # Ajouter ce qui manque
        missing = []
        if not any(c.isupper() for c in pwd):
            missing.append('U')
        if not any(c.islower() for c in pwd):
            missing.append('L')
        if not any(c.isdigit() for c in pwd):
            missing.append('D')
        if not any(c in self.special_chars for c in pwd):
            missing.append('S')
        
        # Ajouter les caractères manquants intelligemment
        additions = []
        for req in missing:
            if req == 'U':
                additions.append(random.choice(string.ascii_uppercase))
            elif req == 'L':
                additions.append(random.choice(string.ascii_lowercase))
            elif req == 'D':
                additions.append(random.choice(string.digits))
            elif req == 'S':
                additions.append(random.choice(self.special_chars))
        
        # Ajouter à la fin ou mélanger
        if len(pwd) >= 6:
            # Insérer au milieu pour plus de naturel
            pos = len(pwd) // 2
            pwd = pwd[:pos] + ''.join(additions) + pwd[pos:]
        else:
            pwd = pwd + ''.join(additions)
        
        # Vérifier longueur minimum
        if len(pwd) < 8:
            pwd = pwd + random.choice(string.digits) + random.choice(self.special_chars)
        
        return pwd
    
    def generate_name_based_patterns(self, info):
        """Génère des patterns basés sur le nom"""
        patterns = []
        
        first = info.get('prenom', '').strip()
        last = info.get('nom', '').strip()
        
        if first and last:
            # Patterns de base
            base_combinations = [
                f"{first.capitalize()}{last.capitalize()}",
                f"{last.capitalize()}{first.capitalize()}",
                f"{first}{last}",
                f"{last}{first}",
                f"{first[:3]}{last[:3]}",
                f"{last[:3]}{first[:3]}",
                f"{first}{last[:2]}",
                f"{last}{first[:2]}",
            ]
            
            # Ajouter dates communes
            years = ['2024', '2023', '2022', '2021', '2020', '2019', '2018']
            specials = ['!', '@', '#', '$', '%', '!@', '#$', '!@#']
            
            for base in base_combinations:
                for year in years:
                    for special in specials:
                        # Pattern: NomAnnéeSpécial
                        pattern = f"{base}{year}{special}"
                        if self.validate_complexity(pattern):
                            patterns.append(pattern)
                        
                        # Pattern: SpécialNomAnnée
                        pattern = f"{special}{base}{year}"
                        if self.validate_complexity(pattern):
                            patterns.append(pattern)
        
        return patterns
    
    def generate_date_based_patterns(self, info):
        """Génère des patterns basés sur les dates"""
        patterns = []
        
        birth_date = info.get('naissance', '')
        if birth_date and len(birth_date) == 8:
            day = birth_date[:2]
            month = birth_date[2:4]
            year_full = birth_date[4:]
            year_short = birth_date[6:]
            
            dates = [birth_date, day+month, month+day, year_full, year_short]
            
            names = []
            if info.get('prenom'):
                names.append(info['prenom'].capitalize())
            if info.get('nom'):
                names.append(info['nom'].capitalize())
            if info.get('pseudo'):
                names.append(info['pseudo'].capitalize())
            
            for name in names:
                for date in dates:
                    for special in ['!', '@', '#', '$']:
                        pattern = f"{name}{date}{special}"
                        if self.validate_complexity(pattern):
                            patterns.append(pattern)
                        
                        pattern = f"{date}{name}{special}"
                        if self.validate_complexity(pattern):
                            patterns.append(pattern)
        
        return patterns
    
    def generate_email_based_patterns(self, info):
        """Génère des patterns basés sur l'email"""
        patterns = []
        
        email = info.get('email', '')
        if email and '@' in email:
            username = email.split('@')[0]
            domain = email.split('@')[1].split('.')[0]
            
            # Variations de l'email
            email_vars = [
                username,
                username.capitalize(),
                username.upper(),
                domain,
                domain.capitalize(),
                username[:4] + domain[:3],
                domain[:3] + username[:4],
            ]
            
            years = ['2024', '2023', '2022', '1', '12', '123', '1234']
            specials = ['!', '@', '#', '$', '%', '&', '*']
            
            for evar in email_vars:
                for year in years:
                    for special in specials:
                        # Pattern avec complexité
                        pattern = f"{evar}{year}{special}"
                        pattern = self.enforce_complexity(pattern)
                        if self.validate_complexity(pattern):
                            patterns.append(pattern)
        
        return patterns
    
    def generate_company_based_patterns(self, info):
        """Génère des patterns basés sur l'entreprise"""
        patterns = []
        
        company = info.get('entreprise', '').strip()
        job = info.get('poste', '').strip()
        
        if company:
            company_vars = [
                company,
                company.lower(),
                company.upper(),
                company.capitalize(),
                company.replace(' ', ''),
                company[:4],
                company[-4:],
            ]
            
            for cvar in company_vars:
                for year in ['2024', '2023', '2022']:
                    for special in ['!', '@', '#']:
                        pattern = f"{cvar}{year}{special}"
                        pattern = self.enforce_complexity(pattern)
                        if self.validate_complexity(pattern):
                            patterns.append(pattern)
        
        if job:
            job_vars = [job, job.capitalize(), job.upper()]
            for jvar in job_vars:
                pattern = f"{jvar}2024!"
                pattern = self.enforce_complexity(pattern)
                if self.validate_complexity(pattern):
                    patterns.append(pattern)
        
        return patterns
    
    def generate_keyword_based_patterns(self, info):
        """Génère des patterns basés sur les mots-clés"""
        patterns = []
        
        keywords = info.get('mots_cles', [])
        keywords.extend([info.get('sport', ''), info.get('hobby', ''), 
                        info.get('ville', ''), info.get('equipe', ''),
                        info.get('artiste', '')])
        
        keywords = [k for k in keywords if k.strip()]
        
        for keyword in keywords:
            if not keyword:
                continue
            
            kw_vars = [
                keyword,
                keyword.capitalize(),
                keyword.upper(),
                keyword.lower(),
            ]
            
            for kw in kw_vars:
                # Pattern simple avec complexité
                for year in ['2024', '123', '1234']:
                    for special in ['!', '@', '#', '$']:
                        pattern = f"{kw}{year}{special}"
                        pattern = self.enforce_complexity(pattern)
                        if self.validate_complexity(pattern):
                            patterns.append(pattern)
        
        return patterns
    
    def generate_common_patterns_with_complexity(self):
        """Génère des patterns communs mais complexes"""
        common = [
            "Password123!",
            "Welcome2024!",
            "Admin@2024",
            "User#2023",
            "Summer2024!",
            "Winter2023@",
            "Spring2024#",
            "Autumn2023$",
            "January2024!",
            "December2023@",
            "Monday2024#",
            "Friday2023$",
            "Secret123!",
            "Secure2024@",
            "Private2023#",
            "ChangeMe2024!",
            "TempPass123!",
            "NewPassword2024!",
            "OldPassword2023@",
        ]
        
        # Filtrer pour complexité
        valid = [p for p in common if self.validate_complexity(p)]
        return valid
    
    def generate_advanced_combinations(self, info):
        """Génère des combinaisons avancées"""
        advanced = set()
        
        # Extraire éléments importants
        elements = []
        
        # Prénom et nom
        if info.get('prenom'):
            elements.append(info['prenom'].capitalize())
            elements.append(info['prenom'].upper())
        if info.get('nom'):
            elements.append(info['nom'].capitalize())
            elements.append(info['nom'].upper())
        
        # Date de naissance (parties)
        if info.get('naissance'):
            bd = info['naissance']
            if len(bd) == 8:
                elements.extend([bd[:2], bd[2:4], bd[4:], bd[6:]])
        
        # Email username
        if info.get('email') and '@' in info['email']:
            user = info['email'].split('@')[0]
            elements.append(user.capitalize())
        
        # Entreprise
        if info.get('entreprise'):
            elements.append(info['entreprise'].capitalize())
        
        # Mots-clés
        if info.get('mots_cles'):
            elements.extend([k.capitalize() for k in info['mots_cles']])
        
        # Filtrer les vides
        elements = [e for e in elements if e]
        
        if len(elements) >= 2:
            # Combinaisons d'éléments
            for i in range(min(3, len(elements))):
                for j in range(min(3, len(elements))):
                    if i != j:
                        combo = f"{elements[i]}{elements[j]}"
                        # Ajouter complexité
                        combo = self.enforce_complexity(combo)
                        if self.validate_complexity(combo):
                            advanced.add(combo)
        
        return advanced
    
    def generate_smart_combinations(self, info):
        """Génère des combinaisons intelligentes"""
        print(f"{self.YELLOW}[🧠] Génération de combinaisons intelligentes...{self.END}")
        
        all_patterns = set()
        
        # 1. Basé sur le nom
        print(f"{self.CYAN}  → Patterns basés sur le nom...{self.END}")
        name_patterns = self.generate_name_based_patterns(info)
        all_patterns.update(name_patterns)
        
        # 2. Basé sur les dates
        print(f"{self.CYAN}  → Patterns basés sur les dates...{self.END}")
        date_patterns = self.generate_date_based_patterns(info)
        all_patterns.update(date_patterns)
        
        # 3. Basé sur l'email
        print(f"{self.CYAN}  → Patterns basés sur l'email...{self.END}")
        email_patterns = self.generate_email_based_patterns(info)
        all_patterns.update(email_patterns)
        
        # 4. Basé sur l'entreprise
        print(f"{self.CYAN}  → Patterns basés sur l'entreprise...{self.END}")
        company_patterns = self.generate_company_based_patterns(info)
        all_patterns.update(company_patterns)
        
        # 5. Basé sur les mots-clés
        print(f"{self.CYAN}  → Patterns basés sur les mots-clés...{self.END}")
        keyword_patterns = self.generate_keyword_based_patterns(info)
        all_patterns.update(keyword_patterns)
        
        # 6. Patterns communs
        print(f"{self.CYAN}  → Patterns communs complexes...{self.END}")
        common_patterns = self.generate_common_patterns_with_complexity()
        all_patterns.update(common_patterns)
        
        # 7. Combinaisons avancées
        print(f"{self.CYAN}  → Combinaisons avancées...{self.END}")
        advanced = self.generate_advanced_combinations(info)
        all_patterns.update(advanced)
        
        # Trier par pertinence
        sorted_patterns = sorted(all_patterns, key=lambda x: (
            -len(x),  # Les plus longs d'abord
            x.count('!') + x.count('@') + x.count('#') + x.count('$'),  # Avec spéciaux
        ))
        
        return sorted_patterns
    
    def save_results(self, passwords, info, filename=None):
        """Sauvegarde les résultats - CORRIGÉ"""
        if not filename:
            base_name = info.get('prenom', 'passwords').lower()
            filename = f"{base_name}_complex_passwords.txt"
        
        with open(filename, 'w', encoding='utf-8') as f:
            for pwd in passwords:
                f.write(pwd + '\n')
        
        print(f"{self.GREEN}[✓] Fichier sauvegardé: {filename}{self.END}")
        return filename
    
    def print_statistics(self, passwords, info):
        """Affiche des statistiques"""
        print(f"\n{self.GREEN}{'='*60}{self.END}")
        print(f"{self.BOLD}📊 STATISTIQUES DE GÉNÉRATION{self.END}")
        print(f"{self.GREEN}{'='*60}{self.END}")
        
        print(f"{self.CYAN}→ Mots de passe générés: {len(passwords)}{self.END}")
        
        # Longueur moyenne
        if passwords:
            avg_len = sum(len(p) for p in passwords) / len(passwords)
            print(f"{self.CYAN}→ Longueur moyenne: {avg_len:.1f} caractères{self.END}")
        
        # Types de patterns
        special_counts = {}
        for pwd in passwords[:100]:  # Analyser les 100 premiers
            for special in self.special_chars:
                if special in pwd:
                    special_counts[special] = special_counts.get(special, 0) + 1
        
        if special_counts:
            top_special = max(special_counts.items(), key=lambda x: x[1])
            print(f"{self.CYAN}→ Caractère spécial le plus utilisé: '{top_special[0]}' ({top_special[1]} fois){self.END}")
        
        # Exemples
        print(f"\n{self.YELLOW}🔍 EXEMPLES DE MOTS DE PASSE GÉNÉRÉS:{self.END}")
        for i, pwd in enumerate(passwords[:10], 1):
            print(f"  {i:2}. {pwd}")
        
        if len(passwords) > 10:
            print(f"  ... et {len(passwords)-10} autres")
    
    def print_usage_instructions(self, filename, info):
        """Affiche les instructions d'utilisation"""
        print(f"\n{self.GREEN}{'='*60}{self.END}")
        print(f"{self.BOLD}🚀 UTILISATION AVEC OUTILS DE TEST{self.END}")
        print(f"{self.GREEN}{'='*60}{self.END}")
        
        email = info.get('email', 'EMAIL_CIBLE')
        
        print(f"\n{self.YELLOW}1. AVEC HYDRA:{self.END}")
        print(f"{self.CYAN}hydra -l {email} -P {filename} \\")
        print("      -t 1 -w 2 -f -V \\")
        print('      https://cible.com https-post-form \\')
        print('      "/login:username=^USER^&password=^PASS^:F=invalid"')
        
        print(f"\n{self.YELLOW}2. AVEC BURP SUITE:{self.END}")
        print(f"{self.CYAN}1. Intercepter requête login → Send to Intruder")
        print(f"2. Position: sélectionner le champ password")
        print(f"3. Payload: Load from {filename}")
        print(f"4. Options: 1 thread, delay 2000ms")
        print(f"5. Start attack et analyser les réponses{self.END}")
        
        print(f"\n{self.GREEN}[✓] Tous les mots de passe respectent:")
        print(f"    • 8+ caractères")
        print(f"    • MAJUSCULE")
        print(f"    • minuscule")
        print(f"    • chiffre")
        print(f"    • caractère spécial{self.END}")
    
    def run(self):
        """Lance l'outil"""
        self.print_banner()
        
        try:
            # 1. Collecter les informations
            info = self.get_user_info_interactive()
            
            # 2. Générer les mots de passe
            print(f"\n{self.YELLOW}[⚡] GÉNÉRATION EN COURS...{self.END}")
            passwords = self.generate_smart_combinations(info)
            
            if not passwords:
                print(f"{self.RED}[!] Aucun mot de passe valide généré{self.END}")
                return
            
            # 3. Sauvegarder
            print(f"\n{self.YELLOW}[💾] SAUVEGARDE...{self.END}")
            filename = self.save_results(passwords, info)
            
            # 4. Statistiques
            self.print_statistics(passwords, info)
            
            # 5. Instructions d'utilisation
            self.print_usage_instructions(filename, info)
            
        except KeyboardInterrupt:
            print(f"\n{self.RED}[!] Interrompu par l'utilisateur{self.END}")
        except Exception as e:
            print(f"\n{self.RED}[!] Erreur: {e}{self.END}")

# Version simple pour exécution directe
if __name__ == "__main__":
    tool = PowerCuppPro()
    tool.run()