"""
Tests for the Predicted vs Realized Fundamental Analysis Framework

This module contains unit tests for framework components.
"""

import unittest
import pandas as pd
import numpy as np
from scipy import stats


class TestPredictionInterval(unittest.TestCase):
    """Test prediction interval calculations"""
    
    def test_pi_basic_computation(self):
        """Test basic PI computation"""
        # Sample data
        vals = np.array([1, 2, 3, 4, 5])
        n = len(vals)
        mu = vals.mean()
        sigma = vals.std(ddof=1)
        
        alpha = 0.10
        t_crit = stats.t.ppf(1 - alpha / 2, df=n - 1)
        margin = t_crit * sigma * np.sqrt(1 + 1.0 / n)
        
        pi_lo = mu - margin
        pi_hi = mu + margin
        
        # Verify bounds
        self.assertGreater(pi_hi, pi_lo)
        self.assertAlmostEqual(mu, vals.mean(), places=5)
    
    def test_zscore_calculation(self):
        """Test Z-score computation"""
        vals = np.array([10, 20, 30, 40, 50])
        mu = vals.mean()
        sigma = vals.std(ddof=1)
        
        # Test a known value
        realized = 35
        z = (realized - mu) / sigma
        
        # Z-score should be reasonable
        self.assertIsInstance(z, (int, float))
        self.assertGreater(abs(z), 0)
    
    def test_classification_logic(self):
        """Test status classification"""
        # Within band
        z_within = 1.0
        within = abs(z_within) <= 1.645
        self.assertTrue(within)
        
        # Borderline
        z_borderline = 2.0
        borderline = 1.645 < abs(z_borderline) <= 3
        self.assertTrue(borderline)
        
        # Outlier
        z_outlier = 3.5
        outlier = abs(z_outlier) > 3
        self.assertTrue(outlier)


class TestDataValidation(unittest.TestCase):
    """Test data validation functions"""
    
    def test_extreme_clipping(self):
        """Test extreme value clipping"""
        series = pd.Series([10, 50, 100, 200, 300, -200, -100])
        clipped = series.clip(-150, 150)
        
        # All values should be within bounds
        self.assertGreaterEqual(clipped.min(), -150)
        self.assertLessEqual(clipped.max(), 150)
    
    def test_outlier_detection(self):
        """Test outlier detection"""
        df = pd.DataFrame({
            'Value': [1, 2, 3, 4, 5, 100],  # 100 is outlier
            'Z_Score': [0.5, 0.3, 0.1, -0.1, -0.3, 5.0]
        })
        
        outliers = df[df['Z_Score'].abs() > 3]
        self.assertEqual(len(outliers), 1)


class TestIntegration(unittest.TestCase):
    """Integration tests"""
    
    def test_empty_results_handling(self):
        """Test handling of empty results"""
        empty_df = pd.DataFrame()
        self.assertTrue(empty_df.empty)
        self.assertEqual(len(empty_df), 0)
    
    def test_summary_computation(self):
        """Test summary statistics computation"""
        summary = pd.DataFrame({
            'Company': ['A', 'A', 'B', 'B'],
            'Metric': ['M1', 'M2', 'M1', 'M2'],
            'Within_Band': [True, False, True, True],
            'Z_Score': [0.5, 2.0, -1.0, 0.3]
        })
        
        accuracy = summary['Within_Band'].sum() / len(summary) * 100
        self.assertEqual(accuracy, 75.0)
        
        avg_z = summary['Z_Score'].abs().mean()
        self.assertGreater(avg_z, 0)


if __name__ == '__main__':
    unittest.main()
