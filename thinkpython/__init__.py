"""Helper package for Think Python notebooks.

Importing this package registers IPython cell magics (add_method_to,
expect_error, expect) and sets a minimal traceback mode.
Submodules (diagram, structshape) are importable as thinkpython.diagram, etc.
"""

import contextlib
import io
import re


def extract_function_name(text):
	"""Find a function definition and return its name."""
	pattern = r"def\s+(\w+)\s*\("
	match = re.search(pattern, text)
	if match:
		return match.group(1)
	return None


try:
	from IPython.core.magic import register_cell_magic
	from IPython.core.magic_arguments import argument, magic_arguments, parse_argstring

	@register_cell_magic
	def add_method_to(args, cell):
		func_name = extract_function_name(cell)
		if func_name is None:
			return "This cell doesn't define any new functions."

		namespace = get_ipython().user_ns
		class_name = args
		cls = namespace.get(class_name, None)
		if cls is None:
			return f"Class '{class_name}' not found."

		old_func = namespace.get(func_name, None)
		if old_func is not None:
			del namespace[func_name]

		get_ipython().run_cell(cell)

		new_func = namespace.get(func_name, None)
		if new_func is None:
			return f"This cell didn't define {func_name}."

		setattr(cls, func_name, new_func)
		del namespace[func_name]

		if old_func is not None:
			namespace[func_name] = old_func

	@register_cell_magic
	def expect_error(line, cell):
		try:
			get_ipython().run_cell(cell)
		except Exception as e:
			get_ipython().run_cell("%tb")

	@magic_arguments()
	@argument("exception", help="Type of exception to catch")
	@register_cell_magic
	def expect(line, cell):
		args = parse_argstring(expect, line)
		exception = eval(args.exception)
		try:
			get_ipython().run_cell(cell)
		except exception as e:
			get_ipython().run_cell("%tb")

	def traceback(mode):
		"""Set the traceback mode."""
		with contextlib.redirect_stdout(io.StringIO()):
			get_ipython().run_cell(f"%xmode {mode}")

	traceback("Minimal")
except (ImportError, NameError):
	pass
