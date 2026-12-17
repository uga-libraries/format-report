import unittest
from merge_format_reports import collection_from_aip


class MyTestCase(unittest.TestCase):

    def test_bmac_peabody(self):
        """Test for the pattern: character after bmac_ is a number"""
        collection_id = collection_from_aip('bmac_2000032edt-1-arch', 'bmac')
        self.assertEqual('peabody', collection_id, "Problem with bmac_peabody")

    def test_bmac_har_ms(self):
        """Test for the pattern: starts with har-ms"""
        collection_id = collection_from_aip('har-ms4063_0011', 'bmac')
        self.assertEqual('har-ms4063', collection_id, "Problem with bmac_har-ms")

    def test_bmac_bmac_wsbn(self):
        """Test for the pattern: starts with bmac_bmac_wsbn"""
        collection_id = collection_from_aip('bmac_bmac_wsbn_0877', 'bmac')
        self.assertEqual('wsbn', collection_id, "Problem with bmac_bmac_wsbn")

    def test_bmac_wrdw(self):
        """Test for the pattern: starts with bmac_wrdw_"""
        collection_id = collection_from_aip('bmac_wrdw_0007', 'bmac')
        self.assertEqual('wrdw-video', collection_id, "Problem with bmac_wrdw")

    def test_bmac_wsbn_three(self):
        """Test for the pattern: starts with bmac_wsbn3"""
        collection_id = collection_from_aip('bmac_wsbn39015', 'bmac')
        self.assertEqual('wsbn', collection_id, "Problem with bmac_wsbn3")

    def test_bmac_walb(self):
        """Test for the pattern: starts with bmac_walb"""
        collection_id = collection_from_aip('bmac_walb_0421', 'bmac')
        self.assertEqual('walb', collection_id, "Problem with bmac_walb")

    def test_bmac_walb_video(self):
        """Test for the pattern: starts with bmac_walb-video"""
        collection_id = collection_from_aip('bmac_walb-video_0134', 'bmac')
        self.assertEqual('walb', collection_id, "Problem with bmac_walb-video")

    def test_bmac_rabbitbox(self):
        """Test for the pattern: starts with rabbitbox"""
        collection_id = collection_from_aip('rabbitbox_0089', 'bmac')
        self.assertEqual('rabbitbox', collection_id, "Problem with bmac_rabbitbox")

    def test_bmac_vanderkt(self):
        """Test for the pattern: starts with vanderkt"""
        collection_id = collection_from_aip('vanderkt_2275', 'bmac')
        self.assertEqual('vanderkt', collection_id, "Problem with bmac_vanderkt")

    def test_bmac_general(self):
        """Tests for the pattern: letters, numbers, and dashes between 'bmac_' and '_'"""

        # This collection ID is letters only
        collection_id = collection_from_aip('bmac_artrosen_0138_01', 'bmac')
        self.assertEqual('artrosen', collection_id, "Problem with bmac_general, letters")

        # This collection ID is letters and a dash
        collection_id = collection_from_aip('bmac_hm-bennettk_0001', 'bmac')
        self.assertEqual('hm-bennettk', collection_id, "Problem with bmac_general, letters and dash")

        # This collection ID is letters, numbers, and dashes
        collection_id = collection_from_aip('bmac_har-ua12-002_005', 'bmac')
        self.assertEqual('har-ua12-002', collection_id, "Problem with bmac_general, letters and numbers and dash")

    def test_bmac_error(self):
        """Test for an AIP ID that does not match any bmac patterns and raises an AttributeError"""
        with self.assertRaises(AttributeError):
            collection_from_aip('error_123', 'bmac')

    def test_dlg_turningpoint_ahc0062f_001(self):
        """Test for an AIP ID that is equal to dlg_turningpoint_ahc0062f-001"""
        collection_id = collection_from_aip('dlg_turningpoint_ahc0062f-001', 'dlg')
        self.assertEqual('geh_ahc-mss820f', collection_id, "Problem with dlg_turningpoint_ahc0062f_001")

    def test_dlg_turningpoint_ahc_v(self):
        """Test for the pattern: starts with turningpoint_ahc and has v"""
        collection_id = collection_from_aip('dlg_turningpoint_ahc0198v-001', 'dlg')
        self.assertEqual('geh_ahc-vis198', collection_id, "Problem with dlg_turningpoint_ahc_v")

    def test_dlg_turningpoint_ahc_letter(self):
        """Test for the pattern: starts with turningpoint_ahc and has a letter but not v"""
        collection_id = collection_from_aip('dlg_turningpoint_ahc0101f-001', 'dlg')
        self.assertEqual('geh_ahc-mss101f', collection_id, "Problem with dlg_turningpoint_ahc")

    def test_dlg_turningpoint_ahc(self):
        """Test for the pattern: starts with turningpoint_ahc and has no additional letter"""
        collection_id = collection_from_aip('dlg_turningpoint_ahc0011-001-008', 'dlg')
        self.assertEqual('geh_ahc-mss11', collection_id, "Problem with dlg_turningpoint_ahc")

    def test_dlg_turningpoint_ghs_bs(self):
        """Test for the pattern: starts with turningpoint_ghs and bs"""
        collection_id = collection_from_aip('dlg_turningpoint_ghs1361bs-001', 'dlg')
        self.assertEqual('g-hi_ms1361-bs', collection_id, "Problem with dlg_turningpoint_ghs_bs")

    def test_dlg_turningpoint_ghs(self):
        """Test for the pattern: starts with turningpoint_ghs and no bs"""
        collection_id = collection_from_aip('dlg_turningpoint_ghs0002-001', 'dlg')
        self.assertEqual('g-hi_ms0002', collection_id, "Problem with dlg_turningpoint_ghs")

    def test_dlg_turningpoint_harg(self):
        """Test for the pattern: starts with turningpoint_harg"""
        collection_id = collection_from_aip('dlg_turningpoint_harg0015-001-002', 'dlg')
        self.assertEqual('guan_ms15', collection_id, "Problem with dlg_turningpoint_harg")

    def test_dlg_batch_gu(self):
        """Test for the pattern: starts with batch_gu"""
        collection_id = collection_from_aip('batch_gua_athensgazette_archival', 'dlg')
        self.assertEqual('dlg_ghn', collection_id, "Problem with dlg_batch_gu")

    def test_dlg_ugalaw(self):
        """Test for the pattern: starts with ugalaw_lspc"""
        collection_id = collection_from_aip('ugalaw_lspc-fy21-22subgrant', 'dlg')
        self.assertEqual('ugalaw_lspc', collection_id, "Problem with dlg_ugalaw")

    def test_dlg_general(self):
        """Tests for the pattern: letters, numbers, dashes, and underscore before an underscore"""

        # This collection ID is just letters and the underscore
        collection_id = collection_from_aip('aarl_afpc_adamscarlton20171104', 'dlg')
        self.assertEqual('aarl_afpc', collection_id, "Problem with dlg_general, letters and underscore")

        # This collection ID is letters, a number and the underscore
        collection_id = collection_from_aip('c8y_gac_gac006', 'dlg')
        self.assertEqual('c8y_gac', collection_id, "Problem with dlg_general, letters and number and underscore")

        # This collection ID is letters, a dash and the underscore
        collection_id = collection_from_aip('eccca_aafp-ec_ecaaam-006', 'dlg')
        self.assertEqual('eccca_aafp-ec', collection_id, "Problem with dlg_general, letters and dash and underscore")

    def test_dlg_error(self):
        """Tests for AIP IDs that does not match any dlg pattern::s and raises an AttributeError"""

        with self.assertRaises(AttributeError):
            collection_from_aip('dlg_turningpoint_error_0001', 'dlg')

        with self.assertRaises(AttributeError):
            collection_from_aip('error_123', 'dlg')

    def test_dlg_hargrett_general(self):
        """Test for the pattern: 3-4 letters, underscore, and any number of letters and numbers before an underscore"""

        # Second part is numbers only
        collection_id = collection_from_aip('guan_1170_harg1170-070-026', 'dlg-hargrett')
        self.assertEqual('guan_1170', collection_id, "Problem with dlg-hargrett_general, numbers")

        # Second part is letters only
        collection_id = collection_from_aip('guan_earnest_e119', 'dlg-hargrett')
        self.assertEqual('guan_earnest', collection_id, "Problem with dlg-hargrett_general, letters")

        # Second part is numbers and letters only
        collection_id = collection_from_aip('guan_0708a_harg0708a-vb01-004', 'dlg-hargrett')
        self.assertEqual('guan_0708a', collection_id, "Problem with dlg-hargrett_general, numbers and letters")

    def test_dlg_hargrett_error(self):
        """Test for an AIP ID that does not match the dlg_hargrett pattern and raises an AttributeError"""
        with self.assertRaises(AttributeError):
            collection_from_aip('error_123', 'dlg-hargrett')

    def test_dlg_magil_ggpd(self):
        """Tests for the pattern: starts with one of the strings indicating dlg_ggpd"""

        # Starts with dlg_ggpd
        collection_id = collection_from_aip('dlg_ggpd_1159899046_2026-01', 'dlg-magil')
        self.assertEqual('dlg_ggpd', collection_id, "Problem with dlg-magil_ggpd, dlg_ggpd")

        # Starts with i-ga-
        collection_id = collection_from_aip('i-ga-ba200-b-pp1-bf5', 'dlg-magil')
        self.assertEqual('dlg_ggpd', collection_id, "Problem with dlg-magil_ggpd, i-ga-")

        # Starts with i-z1223
        collection_id = collection_from_aip('i-z1223-p5-b-pg4-bg46-b9', 'dlg-magil')
        self.assertEqual('dlg_ggpd', collection_id, "Problem with dlg-magil_ggpd, i-z1223")

        # Starts with s-ga-
        collection_id = collection_from_aip('s-ga-ba300-pf5-bm1-b2009', 'dlg-magil')
        self.assertEqual('dlg_ggpd', collection_id, "Problem with dlg-magil_ggpd, s-ga-")

        # Starts with y-ga-
        collection_id = collection_from_aip('y-ga-ba250-b-pa1', 'dlg-magil')
        self.assertEqual('dlg_ggpd', collection_id, "Problem with dlg-magil_ggpd, y-ga-")

        # Starts with y-ha-b321
        collection_id = collection_from_aip('y-ha-b321-b-pg3', 'dlg-magil')
        self.assertEqual('dlg_ggpd', collection_id, "Problem with dlg-magil_ggpd, y-ha-b321")

    def test_dlg_magil_general(self):
        """Test for the pattern: letters and one underscore before the second underscore"""
        collection_id = collection_from_aip('dlg_sanb_abbeville-1913', 'dlg-magil')
        self.assertEqual('dlg_sanb', collection_id, "Problem with dlg-magil_general")

    def test_dlg_magil_error(self):
        """Test for an AIP ID that does not match the dlg_magil pattern and raises an AttributeError"""
        with self.assertRaises(AttributeError):
            collection_from_aip('error_123', 'dlg-magil')

    def test_hargrett_har(self):
        """Tests for the pattern: starts with har-"""

        # Collection id ends before an underscore.
        collection_id = collection_from_aip('har-ua20-002_0003_media', 'hargrett')
        self.assertEqual('har-ua20-002', collection_id, "Problem with hargrett_har, underscore")

        # Collection id ends before a dash.
        collection_id = collection_from_aip('har-ua97-061-155-018', 'hargrett')
        self.assertEqual('har-ua97-061', collection_id, "Problem with hargrett_har, dash")

    def test_hargrett_guan(self):
        """Test for the pattern: starts with guan_caes_0004"""
        collection_id = collection_from_aip('guan_caes_0004-011', 'hargrett')
        self.assertEqual('ua19-010', collection_id, "Problem with hargrett_guan")

    def test_hargrett_web_no_coll(self):
        """Test for the pattern: starts with harg-0000"""
        collection_id = collection_from_aip('harg-0000-web-202111-0001', 'hargrett')
        self.assertEqual('no-coll', collection_id, "Problem with hargrett_web_no_coll")

    def test_hargrett_er_legacy(self):
        """Test for the pattern: starts with harg-ms####er"""
        collection_id = collection_from_aip('harg-ms3770er0003', 'hargrett')
        self.assertEqual('harg-ms3770', collection_id, "Problem with hargrett_er_legacy")

    def test_hargrett_general(self):
        """Tests for the pattern: harg-ms and any numbers or letters following before the next dash or underscore"""
        
        # This is the current ER number
        collection_id = collection_from_aip('harg-ms3086-er-000004', 'hargrett')
        self.assertEqual('harg-ms3086', collection_id, "Problem with hargrett_general, er")

        # This is a web AIP with a collection
        collection_id = collection_from_aip('harg-ms4534-web-202405-0001', 'hargrett')
        self.assertEqual('harg-ms4534', collection_id, "Problem with hargrett_general, web")

        # This is a scan with letters
        collection_id = collection_from_aip('harg-ms1283a-001-007', 'hargrett')
        self.assertEqual('harg-ms1283a', collection_id, "Problem with hargrett_general, scan_letters")

        # This is a scan with no letters
        collection_id = collection_from_aip('harg-ms1283-002-042', 'hargrett')
        self.assertEqual('harg-ms1283', collection_id, "Problem with hargrett_general, scan_no_letters")

        # This has an underscore after the collection instead of a dash
        collection_id = collection_from_aip('harg-ms4580_0001_media', 'hargrett')
        self.assertEqual('harg-ms4580', collection_id, "Problem with hargrett_general, underscore")

    def test_hargrett_error(self):
        """Test for an AIP ID that does not match any hargrett patterns and raises an AttributeError"""
        with self.assertRaises(AttributeError):
            collection_from_aip('wrong_123', 'hargrett')

    def test_magil_ggp(self):
        """Test for the pattern: magil-ggp-7 numbers-4 numbers-2 numbers"""
        collection_id = collection_from_aip('magil-ggp-2508399-2022-05', 'magil')
        self.assertEqual('no-coll', collection_id, "Problem with magil_ggp")

    def test_magil_error(self):
        """Test for an AIP ID that does not match the magil pattern and raises an AttributeError"""
        with self.assertRaises(AttributeError):
            collection_from_aip('wrong_123', 'magil')

    def test_russell_general(self):
        """Tests for the pattern: rbrl, dash (optional), 3 numbers"""

        # This AIP ID is used for digital archives
        collection_id = collection_from_aip('rbrl-153-er-000015', 'russell')
        self.assertEqual('rbrl153', collection_id, "Problem with russell_general, digital")

        # This AIP ID is used for oral histories
        collection_id = collection_from_aip('rbrl361aohp-002_media', 'russell')
        self.assertEqual('rbrl361', collection_id, "Problem with russell_general, oral histories")

        # This AIP ID is used for web AIPs
        collection_id = collection_from_aip('rbrl-057-web-202302-0001', 'russell')
        self.assertEqual('rbrl057', collection_id, "Problem with russell_general, web")

    def test_russell_error(self):
        """Test for an AIP ID that does not match the russell pattern and raises an AttributeError"""
        with self.assertRaises(AttributeError):
            collection_from_aip('error_123', 'russell')

    def test_retd(self):
        """Test for an AIP ID from UGAResETD, which does not have collections"""
        collection_id = collection_from_aip('etd-doctoral_last_first_200512_phd', 'retd')
        self.assertEqual('no-coll', collection_id, "Problem with retd")

    def test_value_error(self):
        """Test for a group that does match any of the groups and raises a ValueError"""
        with self.assertRaises(ValueError):
            collection_from_aip('error_123', 'error')


if __name__ == '__main__':
    unittest.main()
