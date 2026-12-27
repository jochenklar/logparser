import io
import os
from contextlib import redirect_stdout
from unittest import TestCase
from unittest.mock import patch

from logparser.main import _build_parser


@patch.dict(os.environ, {}, clear=True)
class CommandLineTests(TestCase):
    def test_documented_long_options(self):
        args = _build_parser().parse_args(['access.log', '--format=json', '--host=example.org', '--chunking', '20'])
        self.assertEqual(args.input_paths, ['access.log'])
        self.assertEqual(args.format, 'json')
        self.assertEqual(args.host, 'example.org')
        self.assertEqual(args.chunking, 20)

    def test_short_and_long_options_match(self):
        parser = _build_parser()
        short = parser.parse_args([
            '-f', 'csv', '-o', 'out', '-d', 'example', '-g', 'example.mmdb',
            '-a', 'weekly', '-s', 'data', '-c', '10', 'access.log',
        ])
        long = parser.parse_args([
            '--format', 'csv', '--output-path', 'out', '--database', 'example', '--geoip2-database', 'example.mmdb',
            '--anon', 'weekly', '--salts', 'data', '--chunking', '10', 'access.log',
        ])
        self.assertEqual(short, long)

    def test_h_still_shows_help(self):
        with redirect_stdout(io.StringIO()), self.assertRaises(SystemExit) as exit_info:
            _build_parser().parse_args(['-h'])
        self.assertEqual(exit_info.exception.code, 0)
