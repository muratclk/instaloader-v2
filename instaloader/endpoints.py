"""Centralized registry of Instagram GraphQL query hashes and doc_ids.

All endpoint identifiers are maintained here so they can be updated in one place
when Instagram revokes or rotates them. Override any value at runtime via the
environment variable ``INSTALOADER_DOCID_<KEY>`` or ``INSTALOADER_QUERYHASH_<KEY>``.

Example:
    export INSTALOADER_DOCID_USER_POSTS=99999999999999999
"""

import os
from typing import Dict

# doc_id-based GraphQL endpoints (POST method)
_DOC_IDS: Dict[str, str] = {
    # Profile.get_posts() — user timeline
    "USER_POSTS": "34579740524958711",
    # Profile._obtain_metadata() — search user by username
    "SEARCH_USER": "26347858941511777",
    # Profile._obtain_metadata() — get user profile info
    "USER_INFO": "25980296051578533",
    # Post._obtain_metadata() — get post by shortcode
    "POST_BY_SHORTCODE": "8845758582119845",
    # Profile.get_reels() — user reels/clips
    "USER_REELS": "7845543455542541",
}

# query_hash-based GraphQL endpoints (GET method)
_QUERY_HASHES: Dict[str, str] = {
    # get_stories() — stories tray
    "STORIES_TRAY": "d15efd8c0c5b23f0ef71f18bf363c704",
    # get_stories() — reel data for user IDs
    "REEL_DATA": "303a4ae99711322310f25250d988f3b7",
    # get_highlights() — user profile with highlights (fallback)
    "USER_HIGHLIGHTS": "7c16654f22c819fb63d1183034a5162f",
    # test_login() / get_own_profile() — current user profile
    "CURRENT_USER": "d6f4427fbe92d846298cf93df0b937d3",
    # Profile.get_followers()
    "FOLLOWERS": "ad99dd9d3646cc3c0dda65debcd266a7",
    # Highlight._fetch_items() — story/highlight items (legacy fallback)
    "HIGHLIGHT_ITEMS": "45246d3fe16ccc6577e0bd297a5db1ab",
    # Profile.get_saved_posts()
    "SAVED_POSTS": "f883d95537fbcd400f466f63d42bd8a1",
    # Profile.get_tagged_posts()
    "TAGGED_POSTS": "e31a871f7301132ceaab56507a66bbb7",
    # Profile.get_igtv_posts()
    "IGTV_POSTS": "bc78b344a68ed16dd5d7f264681c4c76",
    # Profile.has_public_story
    "PUBLIC_STORY_CHECK": "9ca88e465c3f866a76f7adee3871bdd8",
    # Hashtag.get_posts_resumable()
    "HASHTAG_POSTS": "9b498c08113f1e09617a1703c22b2f32",
}

# iPhone API query_id for highlights (web GraphQL fallback)
_IPHONE_QUERY_IDS: Dict[str, str] = {
    "HIGHLIGHTS_TRAY_WEB": "9957820854288654",
}


def doc_id(key: str) -> str:
    """Get a doc_id by registry key, with env var override support."""
    env_val = os.environ.get(f"INSTALOADER_DOCID_{key}")
    if env_val:
        return env_val
    if key not in _DOC_IDS:
        raise KeyError(f"Unknown doc_id key: {key}. Available: {list(_DOC_IDS.keys())}")
    return _DOC_IDS[key]


def query_hash(key: str) -> str:
    """Get a query_hash by registry key, with env var override support."""
    env_val = os.environ.get(f"INSTALOADER_QUERYHASH_{key}")
    if env_val:
        return env_val
    if key not in _QUERY_HASHES:
        raise KeyError(f"Unknown query_hash key: {key}. Available: {list(_QUERY_HASHES.keys())}")
    return _QUERY_HASHES[key]


def iphone_query_id(key: str) -> str:
    """Get an iPhone API query_id by registry key."""
    env_val = os.environ.get(f"INSTALOADER_IPHONEQUERYID_{key}")
    if env_val:
        return env_val
    if key not in _IPHONE_QUERY_IDS:
        raise KeyError(f"Unknown iphone_query_id key: {key}. Available: {list(_IPHONE_QUERY_IDS.keys())}")
    return _IPHONE_QUERY_IDS[key]
