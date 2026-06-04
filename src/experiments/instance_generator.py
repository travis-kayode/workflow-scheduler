import random
from typing import Any


def generate_instance(config, seed = None): 
    num_steps = config["num_steps"]
    num_users = config["num_users"]
    num_sod = config["num_sod"]
    num_bod = config["num_bod"]
    auth_density = config["auth_density"]

    if num_steps <= 0:
        raise ValueError("num_steps must be > 0")
    if num_users <= 0:
        raise ValueError("num_users must be > 0")
    if not (0 < auth_density <= 1):
        raise ValueError("auth_density must be in the range (0, 1]")

    rng = random.Random(seed)

    steps = [f"s{i}" for i in range(1, num_steps + 1)]
    users = [f"u{i}" for i in range(1, num_users + 1)]

    auth: dict[str, list[str]] = {}
    for step in steps:
        authorised = [user for user in users if rng.random() < auth_density]

        
        if not authorised:
            authorised = [rng.choice(users)]

        auth[step] = authorised

    all_pairs = [(steps[i], steps[j]) for i in range(len(steps)) for j in range(i + 1, len(steps))]
    rng.shuffle(all_pairs)

    max_pairs = len(all_pairs)
    if num_sod > max_pairs:
        raise ValueError(f"num_sod cannot exceed {max_pairs} for {num_steps} steps")
    sod = all_pairs[:num_sod]

    remaining_pairs = [pair for pair in all_pairs if pair not in sod]
    if num_bod > len(remaining_pairs):
        raise ValueError(f"num_bod cannot exceed {len(remaining_pairs)} after choosing SoD pairs")
    bod = remaining_pairs[:num_bod]

    return {
        "steps": steps,
        "users": users,
        "auth": auth,
        "sod": sod,
        "bod": bod,
    }