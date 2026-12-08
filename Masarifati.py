#!/usr/bin/env python3
# -- coding: utf-8 --
"""
Masrifati — مُتَبَعّ المصاريف
Multilingual personal expense tracker: Arabic, French, English.

Usage:
    python masrifati.py
"""

import csv
import json
import os
import sys
from datetime import datetime
from pathlib import Path

DATA_FILE = Path.home() / ".masrifati_data.json"
LANG_FILE = Path.home() / ".masrifati_lang.json"

TRANSLATIONS = {
    "ar": {
        "choose_language": "اختر اللغة:",
        "invalid_choice": "اختيار غير صحيح. حاول مرة أخرى.",
        "menu": """
==============================
مُتَبَعّ المصاريف
==============================
1. إضافة دخل
2. إضافة مصروف
3. عرض كل العمليات
4. عرض الملخص المالي
5. تصفية حسب الشهر
6. تصفية حسب التصنيف
7. تصدير العمليات إلى CSV
8. حذف عملية
9. حذف جميع العمليات
10. تغيير اللغة
0. خروج
""",
        "choice": "اختر رقمًا: ",
        "amount": "أدخل المبلغ: ",
        "invalid_amount": "المبلغ غير صحيح.",
        "note": "أدخل وصفًا (اختياري): ",
        "date": "أدخل التاريخ YYYY-MM-DD أو اضغط Enter لتاريخ اليوم: ",
        "invalid_date": "التاريخ غير صحيح.",
        "income_categories": "تصنيفات الدخل:",
        "expense_categories": "تصنيفات المصاريف:",
        "choose_category": "اختر رقم التصنيف: ",
        "transaction_added": "تمت إضافة العملية بنجاح.",
        "no_transactions": "لا توجد عمليات محفوظة.",
        "transactions": "قائمة العمليات",
        "type": "النوع",
        "income": "دخل",
        "expense": "مصروف",
        "amount_col": "المبلغ",
        "date_col": "التاريخ",
        "category": "التصنيف",
        "note_col": "الوصف",
        "summary": "الملخص المالي",
        "total_income": "إجمالي الدخل",
        "total_expenses": "إجمالي المصاريف",
        "balance": "الرصيد الحالي",
        "month_filter": "أدخل الشهر بصيغة YYYY-MM: ",
        "category_filter": "أدخل اسم التصنيف: ",
        "export_success": "تم تصدير العمليات إلى:",
        "export_error": "تعذر تصدير الملف.",
        "delete_id": "أدخل رقم العملية المراد حذفها: ",
        "invalid_id": "رقم العملية غير صحيح.",
        "deleted": "تم حذف العملية.",
        "confirm_clear": "هل أنت متأكد أنك تريد حذف جميع العمليات؟ (نعم/لا): ",
        "all_deleted": "تم حذف جميع العمليات.",
        "cancelled": "تم الإلغاء.",
        "goodbye": "شكرًا لاستخدامك مُتَبَعّ المصاريف.",
        "currency": "درهم",
        "income_categories_list": ["راتب", "مبيعات", "هدية", "استثمار", "أخرى"],
        "expense_categories_list": ["طعام", "نقل", "سكن", "فواتير", "صحة", "تعليم", "تسوق", "ترفيه", "أخرى"]
    },
    "fr": {
        "choose_language": "Choisissez la langue :",
        "invalid_choice": "Choix invalide. Réessayez.",
        "menu": """
==============================
Suivi des dépenses
==============================
1. Ajouter un revenu
2. Ajouter une dépense
3. Afficher toutes les opérations
4. Afficher le résumé financier
5. Filtrer par mois
6. Filtrer par catégorie
7. Exporter en CSV
8. Supprimer une opération
9. Supprimer toutes les opérations
10. Changer de langue
0. Quitter
""",
        "choice": "Choisissez un numéro : ",
        "amount": "Entrez le montant : ",
        "invalid_amount": "Montant invalide.",
        "note": "Entrez une description (optionnel) : ",
        "date": "Entrez la date AAAA-MM-JJ ou appuyez sur Entrée pour aujourd’hui : ",
        "invalid_date": "Date invalide.",
        "income_categories": "Catégories de revenus :",
        "expense_categories": "Catégories de dépenses :",
        "choose_category": "Choisissez le numéro de catégorie : ",
        "transaction_added": "Opération ajoutée avec succès.",
        "no_transactions": "Aucune opération enregistrée.",
        "transactions": "Liste des opérations",
        "type": "Type",
        "income": "Revenu",
        "expense": "Dépense",
        "amount_col": "Montant",
        "date_col": "Date",
        "category": "Catégorie",
        "note_col": "Description",
        "summary": "Résumé financier",
        "total_income": "Total des revenus",
        "total_expenses": "Total des dépenses",
        "balance": "Solde actuel",
        "month_filter": "Entrez le mois au format AAAA-MM : ",
        "category_filter": "Entrez le nom de la catégorie : ",
        "export_success": "Opérations exportées vers :",
        "export_error": "Impossible d’exporter le fichier.",
        "delete_id": "Entrez le numéro de l’opération à supprimer : ",
        "invalid_id": "Numéro d’opération invalide.",
        "deleted": "Opération supprimée.",
        "confirm_clear": "Voulez-vous vraiment supprimer toutes les opérations ? (oui/non) : ",
        "all_deleted": "Toutes les opérations ont été supprimées.",
        "cancelled": "Annulé.",
        "goodbye": "Merci d’avoir utilisé Suivi des dépenses.",
        "currency": "MAD",
        "income_categories_list": ["Salaire", "Ventes", "Cadeau", "Investissement", "Autre"],
        "expense_categories_list": ["Alimentation", "Transport", "Logement", "Factures", "Santé", "Éducation", "Shopping", "Loisirs", "Autre"]
    },
    "en": {
        "choose_language": "Choose a language:",
        "invalid_choice": "Invalid choice. Try again.",
        "menu": """
==============================
Expense Tracker
==============================
1. Add income
2. Add expense
3. Show all transactions
4. Show financial summary
5. Filter by month
6. Filter by category
7. Export transactions to CSV
8. Delete a transaction
9. Delete all transactions
10. Change language
0. Exit
""",
        "choice": "Choose a number: ",
        "amount": "Enter amount: ",
        "invalid_amount": "Invalid amount.",
        "note": "Enter a description (optional): ",
        "date": "Enter date YYYY-MM-DD or press Enter for today: ",
        "invalid_date": "Invalid date.",
        "income_categories": "Income categories:",
        "expense_categories": "Expense categories:",
        "choose_category": "Choose category number: ",
        "transaction_added": "Transaction added successfully.",
        "no_transactions": "No transactions saved.",
        "transactions": "Transaction list",
        "type": "Type",
        "income": "Income",
        "expense": "Expense",
        "amount_col": "Amount",
        "date_col": "Date",
        "category": "Category",
        "note_col": "Description",
        "summary": "Financial summary",
        "total_income": "Total income",
        "total_expenses": "Total expenses",
        "balance": "Current balance",
        "month_filter": "Enter month as YYYY-MM: ",
        "category_filter": "Enter category name: ",
        "export_success": "Transactions exported to:",
        "export_error": "Could not export the file.",
        "delete_id": "Enter the transaction number to delete: ",
        "invalid_id": "Invalid transaction number.",
        "deleted": "Transaction deleted.",
        "confirm_clear": "Are you sure you want to delete all transactions? (yes/no): ",
        "all_deleted": "All transactions deleted.",
        "cancelled": "Cancelled.",
        "goodbye": "Thank you for using Expense Tracker.",
        "currency": "MAD",
        "income_categories_list": ["Salary", "Sales", "Gift", "Investment", "Other"],
        "expense_categories_list": ["Food", "Transport", "Housing", "Bills", "Health", "Education", "Shopping", "Entertainment", "Other"]
    }
}


def load_json(path, default):
    try:
        if path.exists():
            with open(path, "r", encoding="utf-8") as file:
                return json.load(file)
    except (json.JSONDecodeError, OSError):
        pass
    return default


def save_json(path, data):
    try:
        with open(path, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)
    except OSError as error:
        print(f"Error saving data: {error}")


def load_transactions():
    return load_json(DATA_FILE, [])


def save_transactions(transactions):
    save_json(DATA_FILE, transactions)


def load_language():
    return load_json(LANG_FILE, "ar")


def save_language(language):
    save_json(LANG_FILE, language)


def choose_language():
    print("1. العربية")
    print("2. Français")
    print("3. English")

    while True:
        choice = input("1 / 2 / 3: ").strip()

        if choice == "1":
            return "ar"
        if choice == "2":
            return "fr"
        if choice == "3":
            return "en"

        print("Invalid choice. / اختيار غير صحيح. / Choix invalide.")


def get_amount(text):
    while True:
        try:
            amount = float(input(text).strip())
            if amount > 0:
                return round(amount, 2)
        except ValueError:
            pass
        print(t("invalid_amount"))


def get_date(text):
    while True:
        value = input(text).strip()
        if not value:
            return datetime.now().strftime("%Y-%m-%d")
        try:
            return datetime.strptime(value, "%Y-%m-%d").strftime("%Y-%m-%d")
        except ValueError:
            print(t("invalid_date"))


def get_category(transaction_type):
    if transaction_type == "income":
        categories = t("income_categories_list")
        print(t("income_categories"))
    else:
        categories = t("expense_categories_list")
        print(t("expense_categories"))

    for index, category in enumerate(categories, start=1):
        print(f"{index}. {category}")

    while True:
        try:
            choice = int(input(t("choose_category")).strip())
            if 1 <= choice <= len(categories):
                return categories[choice - 1]
        except ValueError:
            pass
        print(t("invalid_choice"))


def add_transaction(transaction_type):
    amount = get_amount(t("amount"))
    note = input(t("note")).strip()
    date = get_date(t("date"))
    category = get_category(transaction_type)

    transactions = load_transactions()
    transactions.append({
        "id": len(transactions) + 1,
        "type": transaction_type,
        "amount": amount,
        "date": date,
        "category": category,
        "note": note,
        "created_at": datetime.now().isoformat()
    })

    save_transactions(transactions)
    print(t("transaction_added"))


def show_transactions(transactions=None):
    transactions = transactions if transactions is not None else load_transactions()

    if not transactions:
        print(t("no_transactions"))
        return

    print(f"\n{t('transactions')}")
    print("-" * 80)

    for transaction in transactions:
        transaction_type = t("income") if transaction["type"] == "income" else t("expense")
        print(
            f"#{transaction['id']} | {t('date_col')}: {transaction['date']} | "
            f"{t('type')}: {transaction_type} | {t('amount_col')}: "
            f"{transaction['amount']:.2f} {t('currency')} | "
            f"{t('category')}: {transaction['category']} | "
            f"{t('note_col')}: {transaction['note'] or '-'}"
        )

    print("-" * 80)


def show_summary():
    transactions = load_transactions()

    income = sum(item["amount"] for item in transactions if item["type"] == "income")
    expenses = sum(item["amount"] for item in transactions if item["type"] == "expense")
    balance = income - expenses

    print(f"\n{t('summary')}")
    print("-" * 40)
    print(f"{t('total_income')}: {income:.2f} {t('currency')}")
    print(f"{t('total_expenses')}: {expenses:.2f} {t('currency')}")
    print(f"{t('balance')}: {balance:.2f} {t('currency')}")
    print("-" * 40)


def filter_by_month():
    month = input(t("month_filter")).strip()

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print(t("invalid_date"))
        return

    transactions = [
        item for item in load_transactions()
        if item["date"].startswith(month)
    ]

    show_transactions(transactions)


def filter_by_category():
    category = input(t("category_filter")).strip().lower()

    transactions = [
        item for item in load_transactions()
        if item["category"].lower() == category
    ]

    show_transactions(transactions)


def export_csv():
    transactions = load_transactions()

    if not transactions:
        print(t("no_transactions"))
        return

    file_name = f"masrifati_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"

    try:
        with open(file_name, "w", newline="", encoding="utf-8-sig") as file:
            writer = csv.writer(file)
            writer.writerow([
                "ID", "Date", "Type", "Amount", "Category", "Description"
            ])

            for item in transactions:
                writer.writerow([
                    item["id"],
                    item["date"],
                    item["type"],
                    item["amount"],
                    item["category"],
                    item["note"]
                ])

        print(f"{t('export_success')} {file_name}")
    except OSError:
        print(t("export_error"))


def delete_transaction():
    transactions = load_transactions()

    if not transactions:
        print(t("no_transactions"))
        return

    show_transactions(transactions)

    try:
        transaction_id = int(input(t("delete_id")).strip())
    except ValueError:
        print(t("invalid_id"))
        return

    new_transactions = [
        item for item in transactions if item["id"] != transaction_id
    ]

    if len(new_transactions) == len(transactions):
        print(t("invalid_id"))
        return

    for index, item in enumerate(new_transactions, start=1):
        item["id"] = index

    save_transactions(new_transactions)
    print(t("deleted"))


def delete_all_transactions():
    answer = input(t("confirm_clear")).strip().lower()

    if answer in ["نعم", "oui", "yes", "y"]:
        save_transactions([])
        print(t("all_deleted"))
    else:
        print(t("cancelled"))


def main():
    language = load_language()

    if language not in TRANSLATIONS:
        language = choose_language()
        save_language(language)

    while True:
        print(t("menu"))

        choice = input(t("choice")).strip()

        if choice == "1":
            add_transaction("income")
        elif choice == "2":
            add_transaction("expense")
        elif choice == "3":
            show_transactions()
        elif choice == "4":
            show_summary()
        elif choice == "5":
            filter_by_month()
        elif choice == "6":
            filter_by_category()
        elif choice == "7":
            export_csv()
        elif choice == "8":
            delete_transaction()
        elif choice == "9":
            delete_all_transactions()
        elif choice == "10":
            language = choose_language()
            save_language(language)
        elif choice == "0":
            print(t("goodbye"))
            sys.exit(0)
        else:
            print(t("invalid_choice"))


def t(key):
    return TRANSLATIONS[load_language()][key]


if _name_ == "_main_":
    try:
        main()
    except KeyboardInterrupt:
        print("\nGoodbye / مع السلامة / Au revoir")
