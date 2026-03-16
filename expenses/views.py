from rest_framework.viewsets import ModelViewSet

from .models import Expense
from .serializers import ExpenseSerializer


class ExpenseViewSet(ModelViewSet):
    queryset = Expense.objects.select_related("company", "vehicle", "driver").all()
    serializer_class = ExpenseSerializer
