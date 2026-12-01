
def orthogonal_projection(v, L):
    """
    Compute the orthogonal projection of vector v onto line L.

    :param v: The vector to be projected
    :param L: The line vector defining the direction of projection
    :return: List representing the projection of v onto L
    """
    dot_vL = sum(v1*L1 for v1, L1 in zip(v, L))

    dot_LL = sum(L2*L2 for L2 in L)

    scalar = dot_vL / dot_LL

    return [round(scalar * Li, 3) for Li in L]
    
