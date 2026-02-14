"""Test for macOS espeak-ng path fix.

Verifies that EspeakPhonemizer can initialize without crashing due to
hardcoded build paths. This test specifically validates the fix where
we pass the parent directory to espeak_Initialize() since it appends
/espeak-ng-data internally.
"""

import sys
from pathlib import Path


def test_espeak_phonemizer_initializes_without_crash():
    """Test that EspeakPhonemizer initializes successfully.

    This validates that espeak-ng can find its data files at runtime
    rather than looking for the hardcoded build path from GitHub Actions.
    """
    try:
        from piper.phonemize_espeak import EspeakPhonemizer, ESPEAK_DATA_DIR

        # Verify the data directory exists
        assert Path(ESPEAK_DATA_DIR).exists(), f"espeak-ng-data not found at {ESPEAK_DATA_DIR}"

        # Initialize phonemizer - this will fail on macOS without the fix
        phonemizer = EspeakPhonemizer()

        # If we get here without exception, the fix works
        assert phonemizer is not None

        print("✓ EspeakPhonemizer initialized successfully")
        return True

    except Exception as e:
        print(f"✗ EspeakPhonemizer initialization failed: {e}", file=sys.stderr)
        raise


def test_espeak_data_directory_structure():
    """Verify espeak-ng-data directory has expected structure."""
    from piper.phonemize_espeak import ESPEAK_DATA_DIR

    data_dir = Path(ESPEAK_DATA_DIR)

    # Check for key espeak-ng data files
    required_files = [
        "phontab",
        "phonindex",
        "intonations",
    ]

    for filename in required_files:
        file_path = data_dir / filename
        assert file_path.exists(), f"Required espeak-ng file missing: {filename}"

    print(f"✓ espeak-ng-data directory structure valid at {data_dir}")


if __name__ == "__main__":
    # Allow running directly for quick verification
    print("Testing espeak-ng initialization fix...")
    test_espeak_data_directory_structure()
    test_espeak_phonemizer_initializes_without_crash()
    print("\nAll tests passed!")
