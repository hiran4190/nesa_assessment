from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import AirportNode
from .forms import AirportNodeForm, NthNodeForm, BetweenAirportsForm


def home(request):
    return render(request, 'routes/home.html')


# ── CRUD ──────────────────────────────────────────────────────────────────────

def node_list(request):
    nodes = AirportNode.objects.select_related('parent').all()
    return render(request, 'routes/node_list.html', {'nodes': nodes})


def node_create(request):
    form = AirportNodeForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Airport created.')
        return redirect('node_list')
    return render(request, 'routes/node_form.html', {'form': form, 'title': 'Add Airport'})


def node_edit(request, pk):
    node = get_object_or_404(AirportNode, pk=pk)
    form = AirportNodeForm(request.POST or None, instance=node)
    if form.is_valid():
        form.save()
        messages.success(request, 'Airport updated.')
        return redirect('node_list')
    return render(request, 'routes/node_form.html', {'form': form, 'title': 'Edit Airport'})


def node_delete(request, pk):
    node = get_object_or_404(AirportNode, pk=pk)
    if request.method == 'POST':
        node.delete()
        messages.success(request, 'Airport deleted.')
        return redirect('node_list')
    return render(request, 'routes/node_confirm_delete.html', {'node': node})


# ── Q1 : Nth Left / Right Node (path from root) ───────────────────────────────

def nth_node_search(request):
    result = None
    form = NthNodeForm(request.GET or None)
    if form.is_valid():
        code = form.cleaned_data['airport_code'].upper()
        try:
            node = AirportNode.objects.get(code=code)
            path = node.get_path_from_root()
            result = {'node': node, 'path': path, 'total': path[-1][1]}
        except AirportNode.DoesNotExist:
            messages.error(request, f'Airport "{code}" not found.')
    return render(request, 'routes/nth_node.html', {'form': form, 'result': result})


# ── Q2 : Longest Node by duration ─────────────────────────────────────────────

def longest_node(request):
    nodes = AirportNode.objects.all()
    ranked = sorted(
        [(n, n.get_total_distance_from_root()) for n in nodes],
        key=lambda x: x[1], reverse=True
    )
    return render(request, 'routes/longest_node.html', {'ranked': ranked})


# ── Q3 : Shortest path between two airports ───────────────────────────────────

def between_airports(request):
    result = None
    form = BetweenAirportsForm(request.GET or None)
    if form.is_valid():
        src_code = form.cleaned_data['source'].upper()
        tgt_code = form.cleaned_data['target'].upper()
        try:
            src = AirportNode.objects.get(code=src_code)
            tgt = AirportNode.objects.get(code=tgt_code)
            path, dist = src.get_path_to(tgt)
            result = {'path': path, 'distance': dist, 'src': src, 'tgt': tgt}
        except AirportNode.DoesNotExist as e:
            messages.error(request, str(e))
    return render(request, 'routes/between_airports.html', {'form': form, 'result': result})
