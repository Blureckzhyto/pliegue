In the existing PDFKit app, add a "Split by file size" mode to the Split PDF tool.

The Split view already has modes: by page ranges, every N pages, and max MB. Make sure the "max MB" mode works exactly as follows:

LOGIC (already proven working in a standalone script — replicate this exactly):

    def split_by_size(reader, max_bytes, output_dir, stem):
        import io
        total = len(reader.pages)
        parts = []
        part_num = 1
        start = 0

        while start < total:
            end = start

            while end < total:
                writer = PdfWriter()
                for i in range(start, end + 1):
                    writer.add_page(reader.pages[i])

                buf = io.BytesIO()
                writer.write(buf)
                size = buf.tell()

                if size > max_bytes:
                    if end == start:
                        end += 1  # single page exceeds limit, include it anyway
                    break
                else:
                    end += 1

            writer = PdfWriter()
            for i in range(start, end):
                writer.add_page(reader.pages[i])

            out_path = output_dir / f"{stem}_parte{part_num:02d}.pdf"
            with open(out_path, "wb") as f:
                writer.write(f)

            parts.append(out_path)
            part_num += 1
            start = end

        return parts

UI REQUIREMENTS for this mode:
- A numeric input field labeled "Tamaño máximo por parte (MB)" with default value 24
- The output files go to the same output folder as the other split modes
- Show each part's actual file size in the results list after splitting
- If a single page exceeds the limit, show a warning in the UI (not a crash)
- Run in a background thread like the other modes, with progress bar

Add this to core/pdf_tools.py as split_by_size() and wire it into ui/views/split.py. Do not break the existing split modes.
