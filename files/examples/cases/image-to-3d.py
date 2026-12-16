"""Find an open edge in a reconstructed mesh

A closed triangular surface ordinarily shares each undirected edge between exactly two faces. Enumerate edges in a tetrahedron, then remove its base. This gives a small reliable fixture for checking whether a mesh export preserved all faces.

Removing one face leaves three boundary edges. Counts above two indicate a non-manifold edge. Passing this test does not rule out self-intersections, bad normals or disconnected shells. A deliberately open surface can be valid when the intended output is a sheet rather than a solid.
"""

from collections import Counter

faces = [(0, 1, 2), (0, 3, 1), (1, 3, 2), (2, 3, 0)]


def boundaries(faces):
    counts = Counter(
        tuple(sorted(edge)) for face in faces for edge in zip(face, face[1:] + face[:1])
    )
    return sorted(e for e, n in counts.items() if n == 1)


print(boundaries(faces[:-1]))
assert not boundaries(faces) and len(boundaries(faces[:-1])) == 3
