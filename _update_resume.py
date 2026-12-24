from pathlib import Path

root = Path(__file__).parent

header_old = """      <div class="header-social-links">
        <a href="#" class="twitter"><i class="bi bi-twitter-x"></i></a>
        <a href="#" class="facebook"><i class="bi bi-facebook"></i></a>
        <a href="#" class="instagram"><i class="bi bi-instagram"></i></a>
        <a href="#" class="linkedin"><i class="bi bi-linkedin"></i></a>
      </div>"""

header_new = """      <div class="header-social-links">
        <a href="https://github.com/elyessassi" class="github" target="_blank" rel="noopener"><i class="bi bi-github"></i></a>
        <a href="https://www.linkedin.com/in/elyes-sassi-800037240" class="linkedin" target="_blank" rel="noopener"><i class="bi bi-linkedin"></i></a>
      </div>"""

footer_old = """      <div class="copyright text-center ">
        <p>© <span>Copyright</span> <strong class="px-1 sitename">FolioOne</strong> <span>All Rights Reserved<br></span></p>
      </div>
      <div class="social-links d-flex justify-content-center">
        <a href=""><i class="bi bi-twitter-x"></i></a>
        <a href=""><i class="bi bi-facebook"></i></a>
        <a href=""><i class="bi bi-instagram"></i></a>
        <a href=""><i class="bi bi-linkedin"></i></a>
      </div>"""

footer_new = """      <div class="copyright text-center ">
        <p>© <span>Copyright</span> <strong class="px-1 sitename">Elyes Sassi</strong> <span>All Rights Reserved<br></span></p>
      </div>
      <div class="social-links d-flex justify-content-center">
        <a href="https://github.com/elyessassi" target="_blank" rel="noopener"><i class="bi bi-github"></i></a>
        <a href="https://www.linkedin.com/in/elyes-sassi-800037240" target="_blank" rel="noopener"><i class="bi bi-linkedin"></i></a>
      </div>"""

dropdown_old = """          <li class="dropdown"><a href="#"><span>Dropdown</span> <i class="bi bi-chevron-down toggle-dropdown"></i></a>
            <ul>
              <li><a href="#">Dropdown 1</a></li>
              <li class="dropdown"><a href="#"><span>Deep Dropdown</span> <i class="bi bi-chevron-down toggle-dropdown"></i></a>
                <ul>
                  <li><a href="#">Deep Dropdown 1</a></li>
                  <li><a href="#">Deep Dropdown 2</a></li>
                  <li><a href="#">Deep Dropdown 3</a></li>
                  <li><a href="#">Deep Dropdown 4</a></li>
                  <li><a href="#">Deep Dropdown 5</a></li>
                </ul>
              </li>
              <li><a href="#">Dropdown 2</a></li>
              <li><a href="#">Dropdown 3</a></li>
              <li><a href="#">Dropdown 4</a></li>
            </ul>
          </li>
"""

for p in root.glob("*.html"):
    text = p.read_text(encoding="utf-8")
    orig = text
    if header_old not in text:
        print("MISSING header", p.name)
    if footer_old not in text:
        print("MISSING footer", p.name)
    if dropdown_old not in text:
        print("MISSING dropdown", p.name)
    text = text.replace(header_old, header_new)
    text = text.replace(footer_old, footer_new)
    text = text.replace(dropdown_old, "")
    if text != orig:
        p.write_text(text, encoding="utf-8", newline="\n")
        print("updated", p.name)
