"""Streamlit app and simple CLI for the LLM-assisted paper->skeleton tool."""
from __future__ import annotations

import json
import argparse
import sys
import os
from typing import Optional

# Ensure src is in path
sys.path.insert(0, os.path.dirname(__file__))

import streamlit as st

from paper_parser import extract_method_spec
from codegen import generate_code_skeleton, save_generated_code
import examples


def run_streamlit_app() -> None:
    st.set_page_config(page_title="LLM-Assisted Research Paper → Trading Strategy Skeleton")
    st.title("LLM-Assisted Research Paper → Trading Strategy Skeleton")

    # Sidebar: example selection or custom input
    example_keys = list(examples.EXAMPLE_PAPER_SNIPPETS.keys())
    choice = st.sidebar.selectbox("Choose an example snippet", ["(none)"] + example_keys)
    paper_text = st.sidebar.text_area("Or paste custom paper abstract/methodology here", height=200)

    if choice and choice != "(none)":
        paper_text = examples.EXAMPLE_PAPER_SNIPPETS[choice]

    st.write("### Paper text")
    st.code(paper_text or "(no text provided)")

    if st.button("Extract Method Spec"):
        if not paper_text:
            st.error("Please provide paper text (sidebar or example).")
        else:
            with st.spinner("Calling LLM to extract method spec..."):
                try:
                    spec = extract_method_spec(paper_text)
                    st.session_state["last_spec"] = spec
                    st.success("Method spec extracted")
                    st.json(spec)
                except Exception as exc:
                    st.error(f"Failed to extract method spec: {exc}")

    st.write("---")
    st.write("### Generate code skeleton from last spec")
    spec_area = st.text_area("Edit or paste a method spec (JSON)", value=json.dumps(st.session_state.get("last_spec", {}), indent=2), height=250)

    if st.button("Generate Code Skeleton"):
        try:
            method_spec = json.loads(spec_area)
        except Exception as exc:
            st.error(f"Invalid JSON in spec: {exc}")
            method_spec = None

        if method_spec:
            with st.spinner("Generating code skeleton from spec..."):
                try:
                    code = generate_code_skeleton(method_spec)
                    st.code(code, language="python")
                    # Offer to save
                    if st.button("Save code to generated/generated_strategy.py"):
                        path = save_generated_code(code)
                        st.success(f"Saved to {path}")
                except Exception as exc:
                    st.error(f"Failed to generate code: {exc}")


def run_cli(args: Optional[argparse.Namespace] = None) -> None:
    parser = argparse.ArgumentParser(description="LLM-assisted paper -> strategy skeleton CLI")
    parser.add_argument("--file", type=str, help="Text file containing paper abstract/method text")
    parser.add_argument("--save", action="store_true", help="Save generated code to generated/ folder")
    ns = parser.parse_args() if args is None else args

    if not ns.file:
        print("Please provide --file with paper text")
        return

    with open(ns.file, "r", encoding="utf-8") as f:
        paper_text = f.read()

    print("Extracting method spec...")
    spec = extract_method_spec(paper_text)
    print(json.dumps(spec, indent=2))

    print("Generating code skeleton...")
    code = generate_code_skeleton(spec)
    print(code)

    if ns.save:
        out = save_generated_code(code)
        print(f"Saved generated code to: {out}")


if __name__ == "__main__":
    # Allow running as a simple CLI
    import sys

    if len(sys.argv) > 1:
        run_cli()
    else:
        run_streamlit_app()
