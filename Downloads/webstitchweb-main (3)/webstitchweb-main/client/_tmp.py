from pathlib import Path
path = Path('src/pages/services.tsx')
text = path.read_text()
start = text.index('                    <div>\r\n                      <label className="block mb-2 text-sm font-medium">\r\n                        Business Size')
end = text.index('                    </div>', text.index('</Select>', start)) + len('                    </div>')
print(text[start:end])
