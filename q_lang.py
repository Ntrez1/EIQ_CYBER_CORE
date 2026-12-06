import re

class QLangInterpreter:
    def __init__(self):
        self.global_vars = {}
        self.functions = {}

    def run(self, code):
        lines = code.strip().split('\n')
        self.parse_functions(lines)
        self.execute_block(lines)

    def parse_functions(self, lines):
        current_fn = None
        for line in lines:
            stripped = line.strip()
            if not stripped: continue
            
            if stripped.startswith("fn "):
                match = re.match(r'fn\s+(\w+)\((\w+)\)', stripped)
                if match:
                    current_fn = match.group(1)
                    self.functions[current_fn] = {'arg': match.group(2), 'body': []}
            elif current_fn:
                if line.startswith("    ") or line.startswith("\t"):
                    self.functions[current_fn]['body'].append(stripped)
                else:
                    current_fn = None

    def execute_block(self, lines, local_vars=None):
        if local_vars is None: local_vars = self.global_vars
        
        # Eksekusi baris satu per satu
        i = 0
        while i < len(lines):
            stripped = lines[i].strip()
            
            # Abaikan baris kosong atau deklarasi fungsi di main block
            if not stripped or stripped.startswith("fn "):
                i += 1
                continue

            # Handle IF (dan blok di dalamnya)
            if stripped.startswith("if "):
                # Ambil kondisi, buang 'if' dan ':' atau kurung
                condition = stripped[3:].strip(' :')
                try:
                    # Evaluasi kondisi (contoh: n == 0)
                    is_true = self.evaluate(condition, local_vars)
                    if is_true:
                        # Kumpulkan isi blok if (baris yang menjorok/indentasi)
                        block_lines = []
                        i += 1
                        while i < len(lines) and (lines[i].startswith("    ") or lines[i].startswith("\t")):
                            block_lines.append(lines[i])
                            i += 1
                        # Jalankan isi blok if
                        self.execute_block(block_lines, local_vars)
                        continue # Lanjut ke baris setelah blok if
                    else:
                        # Jika kondisi false, lewati blok if
                        i += 1
                        while i < len(lines) and (lines[i].startswith("    ") or lines[i].startswith("\t")):
                            i += 1
                        continue
                except Exception as e:
                    raise Exception(f"Error pada if: {e}")

            # Handle RETURN
            if stripped.startswith("return "):
                return self.evaluate(stripped[7:], local_vars)

            # Let Variabel
            match_let = re.match(r'let\s+(\w+)\s*=\s*(.+)', stripped)
            if match_let:
                local_vars[match_let.group(1)] = self.evaluate(match_let.group(2), local_vars)
                i += 1
                continue

            # Emit (Print)
            match_emit = re.match(r'emit\((.*)\)', stripped)
            if match_emit:
                args = match_emit.group(1).split(',')
                out_str = ""
                for arg in args:
                    out_str += str(self.evaluate(arg, local_vars))
                print(out_str)
                i += 1
                continue
            
            i += 1

    def evaluate(self, expr, context):
        expr = expr.strip()
        
        if expr.startswith('"') and expr.endswith('"'):
            return expr[1:-1]
        
        if re.match(r'^-?\d+(\.\d+)?$', expr):
            return float(expr) if '.' in expr else int(expr)

        # Handle Operator Perbandingan
        if "==" in expr:
            left, right = expr.split("==", 1)
            return self.evaluate(left, context) == self.evaluate(right, context)
        if "!=" in expr:
            left, right = expr.split("!=", 1)
            return self.evaluate(left, context) != self.evaluate(right, context)
        if "<=" in expr:
            left, right = expr.split("<=", 1)
            return self.evaluate(left, context) <= self.evaluate(right, context)
        if ">=" in expr:
            left, right = expr.split(">=", 1)
            return self.evaluate(left, context) >= self.evaluate(right, context)
        if "<" in expr:
            left, right = expr.split("<", 1)
            return self.evaluate(left, context) < self.evaluate(right, context)
        if ">" in expr:
            left, right = expr.split(">", 1)
            return self.evaluate(left, context) > self.evaluate(right, context)

        match_fn = re.match(r'(\w+)\((.*)\)', expr)
        if match_fn:
            fn_name = match_fn.group(1)
            arg_expr = match_fn.group(2)
            arg_val = self.evaluate(arg_expr, context) if arg_expr else None
            
            if fn_name in self.functions:
                fn = self.functions[fn_name]
                new_context = dict(context)
                new_context[fn['arg']] = arg_val
                return self.execute_block(fn['body'], new_context)
            else:
                raise Exception(f"Fungsi '{fn_name}' tidak ditemukan.")

        try:
            safe_expr = expr
            for var, val in context.items():
                safe_expr = re.sub(rf'\b{var}\b', str(val), safe_expr)
            # Gunakan eval untuk matematika dasar (+, -, *, /)
            return eval(safe_expr, {"__builtins__": None}, {})
        except Exception:
            raise Exception(f"Gagal mengevaluasi: {expr}")

if __name__ == "__main__":
    script = """
fn faktorial(n)
    if (n == 0)
        return 1
    return n * faktorial(n - 1)

let angka = 5
let hasil = faktorial(angka)
emit("Q-Lang: Faktorial dari ", angka, " adalah ", hasil)
"""
    print("[Q-Lang Interpreter Booting...]")
    interpreter = QLangInterpreter()
    try:
        interpreter.run(script)
    except Exception as e:
        print(f"[ERROR]: {e}")
