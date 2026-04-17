from django.db import models


class AirportNode(models.Model):
    code = models.CharField(max_length=10, unique=True)
    parent = models.ForeignKey(
        'self', null=True, blank=True,
        on_delete=models.SET_NULL, related_name='children'
    )
    distance_from_parent = models.FloatField(default=0)
    position = models.CharField(
        max_length=10, blank=True,
        choices=[('left','Left'),('right','Right'),('middle','Middle'),('root','Root')]
    )

    def __str__(self):
        return self.code

    def get_path_from_root(self):
        path, node = [], self
        while node:
            path.append(node)
            node = node.parent
        path.reverse()
        result, cum = [], 0
        for i, n in enumerate(path):
            cum = 0 if i == 0 else cum + n.distance_from_parent
            result.append((n, cum))
        return result

    def get_total_distance_from_root(self):
        total, node = 0, self
        while node.parent:
            total += node.distance_from_parent
            node = node.parent
        return total

    def get_path_to(self, target):
        def ancestors(n):
            path = []
            while n:
                path.append(n)
                n = n.parent
            return path

        src_ancestors = ancestors(self)
        tgt_ancestors = ancestors(target)
        tgt_ids = {n.id for n in tgt_ancestors}

        lca = next((n for n in src_ancestors if n.id in tgt_ids), None)
        if not lca:
            return [], 0

        path_up, node, dist_up = [], self, 0
        while node and node.id != lca.id:
            path_up.append(node)
            dist_up += node.distance_from_parent
            node = node.parent
        path_up.append(lca)

        path_down, node, dist_down = [], target, 0
        while node and node.id != lca.id:
            path_down.append(node)
            dist_down += node.distance_from_parent
            node = node.parent
        path_down.reverse()

        return path_up + path_down, dist_up + dist_down
