from rest_framework.generics import ListAPIView, RetrieveAPIView
from .models import Branch, Process, Deal
from .serializer import BranchSerializer, ProcessSerializer, DealSerializer

class BranchListView(ListAPIView):
    queryset = Branch.objects.all()
    serializer_class = BranchSerializer

class BranchDetailView(RetrieveAPIView):
    queryset = Branch.objects.all()
    serializer_class = BranchSerializer

class ProcessListView(ListAPIView):
    queryset = Process.objects.all()
    serializer_class = ProcessSerializer

    def get_queryset(self):
        branch_id = self.request.query_params.get('branch_id')
        if branch_id:
            return Process.objects.filter(branch_id=branch_id)
        return Process.objects.all()

class ProcessDetailView(RetrieveAPIView):
    queryset = Process.objects.all()
    serializer_class = ProcessSerializer

class DealListView(ListAPIView):
    queryset = Deal.objects.all()
    serializer_class = DealSerializer

    def get_queryset(self):
        process_id = self.request.query_params.get('process_id')
        if process_id:
            return Deal.objects.filter(process_id=process_id)
        return Deal.objects.all()

class DealDetailView(RetrieveAPIView):
    queryset = Deal.objects.all()
    serializer_class = DealSerializer