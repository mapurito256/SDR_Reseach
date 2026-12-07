"""Which GRC blocks touch radio hardware. gr_design may design, validate and
compile flowgraphs that contain them (human hand-off), but refuses to run them;
only sdr_gateway may drive hardware."""
HW_BLOCK_PREFIXES = ("osmosdr_", "soapy_", "uhd_", "iio_", "hackrf_", "rtlsdr_")


def is_hw_block(block_key: str) -> bool:
    return block_key.startswith(HW_BLOCK_PREFIXES)
