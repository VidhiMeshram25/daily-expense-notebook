from django.utils import timezone
from django.shortcuts import get_object_or_404, redirect, render
from .models import Expense


def expense_list(request):
    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        amount = request.POST.get("amount", "").strip()
        category = request.POST.get("category", "Other").strip()
        payment_mode = request.POST.get("payment_mode", "UPI").strip()
        note = request.POST.get("note", "").strip()

        if title and amount:
            try:
                val = float(amount)
                if val > 0:
                    Expense.objects.create(
                        title=title,
                        amount=val,
                        category=category,
                        payment_mode=payment_mode,
                        note=note,
                    )
            except ValueError:
                pass
        return redirect("expense_list")

    selected_category = request.GET.get("category", "All")
    all_expenses = Expense.objects.order_by("-id")

    if selected_category and selected_category != "All":
        expenses = all_expenses.filter(category=selected_category)
    else:
        selected_category = "All"
        expenses = all_expenses

    today = timezone.localdate()
    today_spent = sum(item.amount for item in all_expenses if item.date == today)
    total_spent = sum(item.amount for item in all_expenses)

    categories = ["All", "Food", "Travel", "Study", "Other"]

    return render(
        request,
        "expenses/index.html",
        {
            "expenses": expenses,
            "today_spent": today_spent,
            "total_spent": total_spent,
            "categories": categories,
            "selected_category": selected_category,
        },
    )


def delete_expense(request, expense_id):
    item = get_object_or_404(Expense, id=expense_id)
    if request.method == "POST":
        item.delete()
    return redirect("expense_list")