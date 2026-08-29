from itertools import permutations

from .models import Box, OrderItem


def get_rotations(length, width, height):
    """
    Return all unique orientations of a product.
    """
    return list(
        set(
            permutations(
                (
                    float(length),
                    float(width),
                    float(height),
                )
            )
        )
    )


def validate_item(item):
    """
    Validate order item and its product dimensions/weight.
    """
    product = item.product

    if item.quantity <= 0:
        return False

    if (
        float(product.length) <= 0
        or float(product.width) <= 0
        or float(product.height) <= 0
        or float(product.weight) <= 0
    ):
        return False

    return True


def boxes_overlap(first, second):
    """
    Return True when two 3D rectangular boxes overlap.
    """
    fx, fy, fz, fl, fw, fh = first
    sx, sy, sz, sl, sw, sh = second

    overlap_x = fx < sx + sl and fx + fl > sx
    overlap_y = fy < sy + sw and fy + fw > sy
    overlap_z = fz < sz + sh and fz + fh > sz

    return overlap_x and overlap_y and overlap_z


def can_place_product(
    placed_items,
    position,
    product_size,
    box_size,
):
    """
    Check whether a product can be placed at a position
    inside the box without exceeding the box boundaries
    or overlapping another product.
    """
    x, y, z = position
    pl, pw, ph = product_size

    box_length, box_width, box_height = box_size

    # Check box boundaries.
    if (
        x < 0
        or y < 0
        or z < 0
        or x + pl > box_length
        or y + pw > box_width
        or z + ph > box_height
    ):
        return False

    new_item = (x, y, z, pl, pw, ph)

    # Check collision with every already placed product.
    for existing_item in placed_items:
        if boxes_overlap(new_item, existing_item):
            return False

    return True


def generate_candidate_positions(placed_items):
    """
    Generate positions around all faces/corners of already
    placed products.

    The origin is always considered.
    """
    positions = {(0.0, 0.0, 0.0)}

    for x, y, z, length, width, height in placed_items:
        positions.update(
            {
                # Positive face directions.
                (x + length, y, z),
                (x, y + width, z),
                (x, y, z + height),

                # Combinations of faces.
                (x + length, y + width, z),
                (x + length, y, z + height),
                (x, y + width, z + height),
                (x + length, y + width, z + height),
            }
        )

    return sorted(
        positions,
        key=lambda position: (
            position[2],
            position[1],
            position[0],
        ),
    )


def find_position(placed_items, product_size, box_size):
    """
    Try all candidate positions generated from the
    already placed products.
    """
    candidate_positions = generate_candidate_positions(
        placed_items
    )

    for position in candidate_positions:
        if can_place_product(
            placed_items,
            position,
            product_size,
            box_size,
        ):
            return position

    return None


def pack_products(products, box):
    """
    Try to pack every product unit into the given box.

    Every product is tested in all unique orientations.
    Backtracking is used so that an earlier placement can
    be changed if it prevents later products from fitting.
    """
    box_size = (
        float(box.length),
        float(box.width),
        float(box.height),
    )

    # Larger-volume products first generally reduces
    # unnecessary search.
    products = sorted(
        products,
        key=lambda product: (
            product[0] * product[1] * product[2]
        ),
        reverse=True,
    )

    placed_items = []

    def backtrack(index):
        if index == len(products):
            return True

        length, width, height, _weight = products[index]

        rotations = get_rotations(
            length,
            width,
            height,
        )

        for rotation in rotations:
            candidate_positions = generate_candidate_positions(
                placed_items
            )

            for position in candidate_positions:
                if not can_place_product(
                    placed_items,
                    position,
                    rotation,
                    box_size,
                ):
                    continue

                x, y, z = position
                rl, rw, rh = rotation

                placed_items.append(
                    (
                        x,
                        y,
                        z,
                        rl,
                        rw,
                        rh,
                    )
                )

                if backtrack(index + 1):
                    return True

                placed_items.pop()

        return False

    return backtrack(0)


def find_best_box(order):
    """
    Find the cheapest valid box that can accommodate
    every product unit in the order.
    """
    items = list(
        OrderItem.objects
        .filter(order=order)
        .select_related("product")
    )

    # Empty orders must never receive a box.
    if not items:
        return None

    products = []
    total_weight = 0.0

    for item in items:
        if not validate_item(item):
            return None

        product = item.product
        quantity = item.quantity
        product_weight = float(product.weight)

        total_weight += product_weight * quantity

        # Expand quantity into individual product units.
        for _ in range(quantity):
            products.append(
                (
                    float(product.length),
                    float(product.width),
                    float(product.height),
                    product_weight,
                )
            )

    # Check cheaper boxes first.
    boxes = Box.objects.order_by("cost")

    for box in boxes:

        # Invalid boxes must never be selected.
        if (
            float(box.length) <= 0
            or float(box.width) <= 0
            or float(box.height) <= 0
            or float(box.max_weight) <= 0
            or float(box.cost) < 0
        ):
            continue

        # Total order weight must fit the box capacity.
        if total_weight > float(box.max_weight):
            continue

        # All product units must physically fit.
        if pack_products(products, box):
            return box

    return None
