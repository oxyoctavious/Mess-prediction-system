from __future__ import annotations

from dataclasses import dataclass, field
from math import radians, sin, cos, sqrt, atan2
from typing import Dict, Iterable, List, Sequence, Set, Tuple


@dataclass(frozen=True)
class MessOption:
    """A mess listing that can be scored for recommendation."""

    mess_id: str
    name: str
    cuisines: Set[str]
    avg_monthly_cost: int
    latitude: float
    longitude: float
    tags: Set[str] = field(default_factory=set)


@dataclass
class Interaction:
    """Past user interaction with a mess.

    rating is expected in range [1, 5].
    """

    mess_id: str
    rating: float
    ordered_cuisines: Set[str] = field(default_factory=set)


@dataclass
class UserProfile:
    """User preferences and constraints."""

    preferred_cuisines: Set[str]
    max_monthly_budget: int
    latitude: float
    longitude: float
    preferred_tags: Set[str] = field(default_factory=set)
    interactions: List[Interaction] = field(default_factory=list)


class MessRecommender:
    """Hybrid recommendation engine using preference, budget, location and behavior."""

    def __init__(self, mess_options: Sequence[MessOption]) -> None:
        self._mess_by_id: Dict[str, MessOption] = {m.mess_id: m for m in mess_options}

    def recommend(self, user: UserProfile, top_k: int = 5) -> List[Tuple[MessOption, float]]:
        scored: List[Tuple[MessOption, float]] = []
        behavior = self._behavior_profile(user.interactions)

        for mess in self._mess_by_id.values():
            final_score = self._score_mess(user, mess, behavior)
            scored.append((mess, round(final_score, 4)))

        scored.sort(key=lambda item: item[1], reverse=True)
        return scored[:top_k]

    def _score_mess(
        self,
        user: UserProfile,
        mess: MessOption,
        behavior: Dict[str, float],
    ) -> float:
        cuisine_score = jaccard_similarity(user.preferred_cuisines, mess.cuisines)
        tag_score = jaccard_similarity(user.preferred_tags, mess.tags)

        budget_score = self._budget_score(user.max_monthly_budget, mess.avg_monthly_cost)
        distance_km = haversine_km(user.latitude, user.longitude, mess.latitude, mess.longitude)
        location_score = 1.0 / (1.0 + distance_km)

        behavior_score = behavior.get(mess.mess_id, 0.0)

        return (
            0.35 * cuisine_score
            + 0.2 * budget_score
            + 0.2 * location_score
            + 0.15 * behavior_score
            + 0.1 * tag_score
        )

    @staticmethod
    def _budget_score(budget: int, cost: int) -> float:
        if cost <= budget:
            if budget == 0:
                return 0.0
            return max(0.5, 1 - (budget - cost) / budget)

        overflow_ratio = (cost - budget) / max(budget, 1)
        return max(0.0, 1.0 - overflow_ratio)

    def _behavior_profile(self, interactions: Iterable[Interaction]) -> Dict[str, float]:
        grouped: Dict[str, List[float]] = {}

        for interaction in interactions:
            grouped.setdefault(interaction.mess_id, []).append(interaction.rating)

        behavior_profile: Dict[str, float] = {}
        for mess_id, ratings in grouped.items():
            if mess_id not in self._mess_by_id:
                continue
            normalized = sum(ratings) / (5.0 * len(ratings))
            behavior_profile[mess_id] = min(1.0, max(0.0, normalized))

        return behavior_profile


def jaccard_similarity(left: Set[str], right: Set[str]) -> float:
    if not left and not right:
        return 1.0
    if not left or not right:
        return 0.0

    intersection = len(left.intersection(right))
    union = len(left.union(right))
    return intersection / union


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    radius_km = 6371.0

    d_lat = radians(lat2 - lat1)
    d_lon = radians(lon2 - lon1)

    a = (
        sin(d_lat / 2) ** 2
        + cos(radians(lat1)) * cos(radians(lat2)) * sin(d_lon / 2) ** 2
    )
    c = 2 * atan2(sqrt(a), sqrt(1 - a))
    return radius_km * c
