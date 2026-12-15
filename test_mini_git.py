"""기존 unittest 실행 방식을 유지하는 시험 모음(실제 시험은 tests/)."""
import unittest

from tests.unit.repository_cases import RepositoryTests
from tests.unit.algorithm_cases import GraphAndSortingTests
from tests.integration.command_cases import CommandTests
from tests.e2e.process_cases import ProcessTests
from tests.unit.source_cases import SourceTests
from tests.integration.contract_cases import CompatibilityTests
from tests.integration.final_prep_cases import FinalPrepTests

if __name__ == "__main__":
    unittest.main()
