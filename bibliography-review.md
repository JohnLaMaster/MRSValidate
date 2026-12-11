# Bibliography Review — Ambiguous Cases

Generated: 2026-09-22 11:13 UTC

556 entries need review; 14 cross-entry issues open.

For each item below, follow the authority hierarchy (publisher/DOI record > Crossref > specialized databases > OpenAlex/Semantic Scholar > general web) before recording a decision with `python scripts/apply_decision.py <key> --field <field> --value <value> --confidence <HIGH|MEDIUM|LOW> --source <url-or-description>`. Never invent metadata; if sources conflict, record the conflict instead of guessing.

## Abadi2016

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Abbasi2024

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Abbasi, Soolmaz and Lan, Haoyu and Choupan, Jeiran and Bahaei, Nasim Sheikh and Pandey, Gaurav and Varghese, Bino` vs remote=`Soolmaz Abbasi and Haoyu Lan and Jeiran Choupan and Nasim Sheikh-Bahaei and Gaurav Pandey and Bino Varghese` — author verdict=PARTIAL_MATCH -- author 4: local="Bahaei, Nasim Sheikh" vs remote="Nasim Sheikh-Bahaei" (surname differs: "bahaei" vs "sheikh-bahaei")

## Abragam1983

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1016/0029-5582(61)91110-5` — DOI available but missing locally
- **year** (MEDIUM): local=`1983` vs remote=`1961` — mismatch
- **journal** (MEDIUM): local=`(missing)` vs remote=`Nuclear Physics` — missing locally
- **volume** (MEDIUM): local=`(missing)` vs remote=`28` — missing locally
- **number** (MEDIUM): local=`(missing)` vs remote=`1` — missing locally
- **pages** (MEDIUM): local=`614` vs remote=`692-693` — mismatch
- **publisher** (MEDIUM): local=`Clarendon Press` vs remote=`Elsevier BV` — mismatch

## Abraham2008

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Aggarwal2021

- Source of remote metadata: `crossref:doi`
- **address** (LOW): local=`(missing)` vs remote=`(none found)` — conference city missing -- add the city (or 'Virtual' if held remotely) via apply_decision.py

## Alexandari2020

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Alger2010

- Source of remote metadata: `crossref:doi`
- **title** (MEDIUM): local=`Quantitative proton magnetic resonance spectroscopy and spectroscopic imaging of the brain: A didactic review` vs remote=`Quantitative Proton Magnetic Resonance Spectroscopy and Spectroscopic Imaging of the Brain` — titles differ beyond formatting

## Alic2014

- Source of remote metadata: `crossref:doi`
- **isbn_format** (LOW): local=`1932-6203 (Electronic)\r1932-6203 (Linking)` vs remote=`(none found)` — isbn contains hyphens/spaces but isn't a single clean ISBN/ISSN once stripped (multiple values, '(Print)'/'(Electronic)'/'(Linking)' annotations, or similar) -- review manually rather than risk mangling it

## Alsubaje2025

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Alsubaje, Mohammed and Perera, Sirani M. and Gu, Linxia and Subasi, Sean B. and Andronesi, Ovidiu C. and Li, Xianqi` vs remote=`Mohammed Alsubaie and Sirani M. Perera and Linxia Gu and Sean B. Subasi and Ovidiu C. Andronesi and Xianqi Li` — author verdict=PARTIAL_MATCH -- author 1: local="Alsubaje, Mohammed" vs remote="Mohammed Alsubaie" (surname differs: "alsubaje" vs "alsubaie")

## Alves2024

- Source of remote metadata: `crossref:doi`
- **number_format** (LOW): local=`March` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)
- **author** (MEDIUM): local=`Alves, Brayan and Simicic, Dunja and Mosso, Jessie and {Thanh Phong}, L. and Briand, Guillaume and Bogner, Wolfgang and Lanz, Bernard and Strasser, Bernhard and Klauser, Antoine and Cudalbu, Cristina` vs remote=`Brayan Alves and Dunja Simicic and Jessie Mosso and Thanh Phong Lê and Guillaume Briand and Wolfgang Bogner and Bernard Lanz and Bernhard Strasser and Antoine Klauser and Cristina Cudalbu` — author verdict=PARTIAL_MATCH -- author 4: local="Thanh Phong, L." vs remote="Thanh Phong Lê" (surname differs: "thanh phong" vs "lê")

## Amari2000

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Andronesi2010

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1002/mrm.22535` — DOI available but missing locally
- **journal** (MEDIUM): local=`Magnetic resonance in medicine` vs remote=`Magnetic Resonance in Medicine` — mismatch
- **publisher** (MEDIUM): local=`Wiley Online Library` vs remote=`Wiley` — mismatch

## Andronesi2021

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Andronesi, Ovidiu C. and Bhattacharyya, Pallab K. and Bogner, Wolfgang and Choi, In Young and Hess, Aaron T. and Lee, Phil and Meintjes, Ernesta M. and Tisdall, M. Dylan and Zaitzev, Maxim and van der Kouwe, Andr{\'{e}}` vs remote=`Ovidiu C. Andronesi and Pallab K. Bhattacharyya and Wolfgang Bogner and In‐Young Choi and Aaron T. Hess and Phil Lee and Ernesta M. Meintjes and M. Dylan Tisdall and Maxim Zaitsev and André van der Kouwe` — author verdict=PARTIAL_MATCH -- author 9: local="Zaitzev, Maxim" vs remote="Maxim Zaitsev" (surname differs: "zaitzev" vs "zaitsev")

## Ansari1959

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Arjovsky2016

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Arjovsky2017

- Source of remote metadata: `crossref:query`
- **address** (LOW): local=`(missing)` vs remote=`(none found)` — conference city missing -- add the city (or 'Virtual' if held remotely) via apply_decision.py
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1201/9781003281344-13` — DOI available but missing locally
- **title** (MEDIUM): local=`Wasserstein Generative Adversarial Networks` vs remote=`Wasserstein Generative Adversarial Network (WGAN)` — titles differ beyond formatting
- **author** (LOW): local=`Arjovsky, Martin and Chintala, Soumith and Bottou, L{\'{e}}on` vs remote=`Mehdi Ghayoumi` — author verdict=MISMATCH -- 3 local author(s) vs 1 remote -- different count
- **year** (MEDIUM): local=`2017` vs remote=`2023` — mismatch
- **journal** (MEDIUM): local=`Proceedings of the 34th International Conference on Machine Learning` vs remote=`Proceedings of the Generative Adversarial Networks in Practice` — mismatch
- **pages** (MEDIUM): local=`(missing)` vs remote=`401-435` — missing locally
- **publisher** (MEDIUM): local=`(missing)` vs remote=`Chapman and Hall/CRC` — missing locally

## Arjovsky2019

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Arora2022

- Source of remote metadata: `none`
- **address** (LOW): local=`(missing)` vs remote=`(none found)` — conference city missing -- add the city (or 'Virtual' if held remotely) via apply_decision.py
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Atkinson-Clement2017

- Source of remote metadata: `crossref:doi`
- **number_format** (LOW): local=`July` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)

## Avanzo2017

- Source of remote metadata: `crossref:doi`
- **isbn_format** (LOW): local=`1724-191X (Electronic) 1120-1797 (Linking)` vs remote=`(none found)` — isbn contains hyphens/spaces but isn't a single clean ISBN/ISSN once stripped (multiple values, '(Print)'/'(Electronic)'/'(Linking)' annotations, or similar) -- review manually rather than risk mangling it

## Azad2023

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Azizzadenesheli2019

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Ba2013

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Ba2016

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Bablok1988a

- Source of remote metadata: `crossref:doi`
- **title** (LOW): local=`Comparison of several regression procedures for
               method comparison studies and determination of
               sample sizes. {A}pplication of linear regression
               procedures for method comparison studies in
               {C}linical {C}hemistry, {P}art {III}` vs remote=`A General Regression Procedure for Method Transformation. Application of Linear Regression Procedures for Method Comparison Studies in Clinical Chemistry, Part III` — titles substantially different -- possible wrong match

## Banerjee2023

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Banerjee, Imon and Bhattacharjee, Kamanasish and Burns, John L and Trivedi, HariSaptarshi Purkayastha and Seyyed-Kalantari, Laleh and Patel, Bhavik N. and Shiradkar, Rakesh and Gichoya, Judy` vs remote=`Imon Banerjee and Kamanasish Bhattacharjee and John L. Burns and Hari Trivedi and Saptarshi Purkayastha and Laleh Seyyed-Kalantari and Bhavik N. Patel and Rakesh Shiradkar and Judy Gichoya` — author verdict=PARTIAL_MATCH -- 8 local author(s) vs 9 remote -- different count

## Barz2020

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1109/wacv45572.2020.9093286` — DOI available but missing locally
- **journal** (MEDIUM): local=`Proceedings of the IEEE Winter Conference on Applications of Computer Vision` vs remote=`Proceedings of the 2020 IEEE Winter Conference on Applications of Computer Vision` — mismatch

## Bassey2021

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Basu1968

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1214/aoms/1177698140` — DOI available but missing locally
- **publisher** (MEDIUM): local=`(missing)` vs remote=`Institute of Mathematical Statistics` — missing locally

## Baumgartner1998

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Baumgartner, Werner and Weil, Peter and Schindler, H` vs remote=`W. Baumgartner and P. WeiB and H. Schindler` — author verdict=PARTIAL_MATCH -- author 2: local="Weil, Peter" vs remote="P. WeiB" (surname differs: "weil" vs "weib")

## Baydin2018

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Bazgir2018

- Source of remote metadata: `crossref:doi`
- **volume_format** (LOW): local=`2018-April` vs remote=`(none found)` — volume is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)

## Ben-David2010

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Ben-David, Shai and Blitzer, John and Crammer, Koby and Kulesza, Alex and Pereira, Fernando and {Wor\texttrademark{}an Vaughan}, Jennifer` vs remote=`Shai Ben-David and John Blitzer and Koby Crammer and Alex Kulesza and Fernando Pereira and Jennifer Wortman Vaughan` — author verdict=PARTIAL_MATCH -- author 6: local="Wor\texttrademarkan Vaughan, Jennifer" vs remote="Jennifer Wortman Vaughan" (surname differs: "wor\texttrademarkan vaughan" vs "vaughan")

## Berquist2012

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1055/b-0037-146655` — DOI available but missing locally
- **year** (MEDIUM): local=`2012` vs remote=`2018` — mismatch
- **journal** (MEDIUM): local=`(missing)` vs remote=`MRI of the Musculoskeletal System` — missing locally
- **publisher** (MEDIUM): local=`Lippincott Williams \& Wilkins` vs remote=`Georg Thieme Verlag` — mismatch

## Berrington2021

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1002/mrm.28848` — DOI available but missing locally
- **journal** (MEDIUM): local=`Magnetic resonance in medicine` vs remote=`Magnetic Resonance in Medicine` — mismatch
- **publisher** (MEDIUM): local=`Wiley Online Library` vs remote=`Wiley` — mismatch

## Berthelot2019

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Bilic-Zulle2011

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Bili{\'{c}}-Zulle, Lidija` vs remote=`Lidija Bilic-Zulle` — author verdict=PARTIAL_MATCH -- author 1: local="Bilić-Zulle, Lidija" vs remote="Lidija Bilic-Zulle" (surname differs: "bilić-zulle" vs "bilic-zulle")

## Bishop2006

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Blaimer2008

- Source of remote metadata: `crossref:doi`
- **number_format** (LOW): local=`August 2007` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)
- **author** (MEDIUM): local=`Blaimer, Martin and Gutberlet, Marcel and Kellman, Peter and Breuer, Felix A and Koestler, Herbert and Griswold, Mark A` vs remote=`Martin Blaimer and Marcel Gutberlet and Peter Kellman and Felix A. Breuer and Herbert Köstler and Mark A. Griswold` — author verdict=PARTIAL_MATCH -- author 5: local="Koestler, Herbert" vs remote="Herbert Köstler" (surname differs: "koestler" vs "köstler")

## Blundell2015

- Source of remote metadata: `crossref:doi`
- **title** (LOW): local=`Weight Uncertainty in Neural Networks Charles` vs remote=`Unsupervised Machine Learning` — titles substantially different -- possible wrong match
- **author** (LOW): local=`Blundell, Charles and Cornebise, Julien and Kavukcuoglu, Koray and Wierstra, Daan` vs remote=`T. Mariprasath and Kumar Reddy Cheepati and Marco Rivera` — author verdict=MISMATCH -- 4 local author(s) vs 3 remote -- different count

## Bottomley

- Source of remote metadata: `crossref:doi`
- **title** (MEDIUM): local=`Selective volume method for performing localized NMR spectroscopy` vs remote=`4480228 Selective volume method for performing localized NMR spectroscopy` — titles differ beyond formatting

## Bouchard2025

- Source of remote metadata: `crossref:doi`
- **number_format** (LOW): local=`July` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)

## Bousmalis2016

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Bouvier2019

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Bradbury2018

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Brosse2020

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Brown2014

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Brown2022

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Buades2010

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Buades, Antoni and Coll, Bartomeu and Morel, Jean-michel and Buades, Antoni and Coll, Bartomeu and A, Jean-michel Morel` vs remote=`A. Buades and B. Coll and J. M. Morel` — author verdict=PARTIAL_MATCH -- 6 local author(s) vs 3 remote -- different count

## Bugler2025

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1002/mrm.30597` — DOI available but missing locally
- **publisher** (MEDIUM): local=`Wiley Online Library` vs remote=`Wiley` — mismatch

## Cai2018

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Calvar2005

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Calvar, J. A. and Meli, F. J. and Romero, C. and Calcagno, M. L. and Y{\'{a}}nez, M. L. and Martinez, A. R. and Lambre, H. and Taratuto, A. L. and Sevlever, G.` vs remote=`J. A. Calvar and F. J. Meli and C. Romero and M. L. Calcagno P. Yánez and A. R. Martinez and H. Lambre and A. L. Taratuto and G. Sevlever` — author verdict=PARTIAL_MATCH -- 9 local author(s) vs 8 remote -- different count

## Carion2020

- Source of remote metadata: `crossref:doi`
- **title** (LOW): local=`End-to-End Object Detection with Transformers` vs remote=`Computer Vision – ECCV 2020` — titles substantially different -- possible wrong match

## Caron2021

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Caron, Mathilde and Touvron, Hugo and Mairal, Julien and Bojanowski, Piotr and Joulin, Armand` vs remote=`Mathilde Caron and Hugo Touvron and Ishan Misra and Herve Jegou and Julien Mairal and Piotr Bojanowski and Armand Joulin` — author verdict=PARTIAL_MATCH -- 5 local author(s) vs 7 remote -- different count

## Cavassila2001

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Cavassila, Sophie and Deval, S. and Huegen, C.` vs remote=`S. Cavassila and S. Deval and C. Huegen and D. van Ormondt and D. Graveron‐Demilly` — author verdict=PARTIAL_MATCH -- 3 local author(s) vs 5 remote -- different count

## Chaitanya2020

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Chandler2019

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Chandravamsi2025

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Chang2017

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Chapaliuk2020

- Source of remote metadata: `crossref:doi`
- **address** (LOW): local=`(missing)` vs remote=`(none found)` — conference city missing -- add the city (or 'Virtual' if held remotely) via apply_decision.py

## Chard2002

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Chard, D. T. and Griffin, C. M. and McLean, M. A. and Kapeller, P. and Kapoor, R. and Thompson, A. J. and Miller, D. H.` vs remote=`D. T. Chard` — author verdict=PARTIAL_MATCH -- 7 local author(s) vs 1 remote -- different count

## Chen2002

- Source of remote metadata: `crossref:doi`
- **number_format** (LOW): local=`1-2` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)

## Chen2017

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Chen2020

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Chen2020e

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Chen2021

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Chen2023

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Chen, Dicheng and Hu, Wanqi and Liu, Huiting and Zhou, Yirong and Qiu, Tianyu and Huang, Yihui and Wang, Zi and Lin, Meijin and Lin, Liangjie and Wu, Zhigang and Wang, Jiazheng and Chen, Hao and Chen, Xi and Yan, Gen and Guo, Di and Lin, Jianzhong and Qu, Xiaobo` vs remote=`Dicheng Chen and Wanqi Hu and Huiting Liu and Yirong Zhou and Tianyu Qiu and Yihui Huang and Zi Wang and Meijin Lin and Liangjie Lin and Zhigang Wu and Jiazheng Wang and Hao Chen and Xi Chen and Gen Yan and Di Guo and Jianzhong Lin and Xiaobo Qu` — author verdict=PARTIAL_MATCH -- author 15: local="Guo, Di" vs remote="Di Guo" (surname differs: "guo" vs "di guo")

## Chen2024

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Chen, Jieneng and Mei, Jiero and Li, Xianhang and Lu, Yongyi and Yu, Qihang and Wei, Yingyue and Luo, Xiangde and Xie, Yutong and Adeli, Ehsan and Wang, Yan and Lungren, Matthew P. and Zhang, Shooting and Xing, Lei and Lu, Le and Yuille, Alan and Zhou, Yuyin` vs remote=`Jieneng Chen and Jieru Mei and Xianhang Li and Yongyi Lu and Qihang Yu and Qingyue Wei and Xiangde Luo and Yutong Xie and Ehsan Adeli and Yan Wang and Matthew P. Lungren and Shaoting Zhang and Lei Xing and Le Lu and Alan Yuille and Yuyin Zhou` — author verdict=PARTIAL_MATCH -- author 6: local="Wei, Yingyue" vs remote="Qingyue Wei" (given-name initials differ: y vs q); author 14: local="Lu, Le" vs remote="Le Lu" (surname differs: "lu" vs "le lu")

## Choi2012

- Source of remote metadata: `crossref:doi`
- **title** (MEDIUM): local=`2-hydroxyglutarate detection by magnetic resonance spectroscopy in subjects with IDH -mutated gliomas` vs remote=`2-hydroxyglutarate detection by magnetic resonance spectroscopy in IDH-mutated patients with gliomas` — titles differ beyond formatting

## Choi2020

- Source of remote metadata: `crossref:doi`
- **number_format** (LOW): local=`August` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)

## Choi2025

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Choi, Youngtae and Hyeong, Du and Kyeong, Lee and Lee, Eun` vs remote=`Youngtae Choi and Du-Hyeong Lee and Kyeong Eun Lee` — author verdict=PARTIAL_MATCH -- 4 local author(s) vs 3 remote -- different count

## Choromanska2015

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Christ2016

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Chung2023

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Chung, Kevin J and Sarno, Danny De and Lee, Ting-yim` vs remote=`Kevin J. Chung and Danny De Sarno and Ting-Yim Lee` — author verdict=PARTIAL_MATCH -- author 2: local="Sarno, Danny De" vs remote="Danny De Sarno" (surname differs: "sarno" vs "de sarno")

## Clarke2021

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Clarke, William T and Stagg, Charlotte J` vs remote=`William T. Clarke and Charlotte J. Stagg and Saad Jbabdi` — author verdict=PARTIAL_MATCH -- 2 local author(s) vs 3 remote -- different count

## Clevert2016

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Cohen2021

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Cokelaer2019

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Conover1999

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Constantino2001

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1016/s0022-2860(01)00591-9` — DOI available but missing locally
- **author** (MEDIUM): local=`Constantino, Mauricio G and Lacerda, Valdemar and {Da Silva}, Gil V J and Tasic, Ljubica and Rittner, Roberto` vs remote=`Mauricio G Constantino and Valdemar Lacerda and Gil V.J da Silva and Ljubica Tasic and Roberto Rittner` — author verdict=PARTIAL_MATCH -- author 3: local="Da Silva, Gil V J" vs remote="Gil V.J da Silva" (surname differs: "da silva" vs "silva")
- **number** (MEDIUM): local=`(missing)` vs remote=`1-3` — missing locally
- **publisher** (MEDIUM): local=`(missing)` vs remote=`Elsevier BV` — missing locally

## Cramer1946

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Cubuk2020

- Source of remote metadata: `crossref:query`
- **address** (LOW): local=`(missing)` vs remote=`(none found)` — conference city missing -- add the city (or 'Virtual' if held remotely) via apply_decision.py
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1109/cvprw50498.2020.00359` — DOI available but missing locally
- **journal** (MEDIUM): local=`Proceedings of the 34th Conference on Neural Information Processing Systems` vs remote=`Proceedings of the 2020 IEEE/CVF Conference on Computer Vision and Pattern Recognition Workshops` — mismatch
- **pages** (MEDIUM): local=`18613--18624` vs remote=`3008-3017` — mismatch
- **publisher** (MEDIUM): local=`Curran Associates, Inc.` vs remote=`IEEE` — mismatch

## Cudalbu2009

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Cudalbu, C. and Mlynrik, V. and Xin, L. and Gruetter, Rolf` vs remote=`C Cudalbu and V Mlynárik and L Xin and Rolf Gruetter` — author verdict=PARTIAL_MATCH -- author 2: local="Mlynrik, V." vs remote="V Mlynárik" (surname differs: "mlynrik" vs "mlynárik")

## Cui2023

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.52202/079017-2370` — DOI available but missing locally
- **year** (MEDIUM): local=`2023` vs remote=`2024` — mismatch
- **journal** (MEDIUM): local=`arXiv` vs remote=`Advances in Neural Information Processing Systems 37` — mismatch
- **pages** (MEDIUM): local=`1--15` vs remote=`74461-74486` — mismatch
- **publisher** (MEDIUM): local=`(missing)` vs remote=`NEURIPS` — missing locally

## Dabov2007

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Dabov, Kostadin and Foi, Alessandro and Katkovnik, Vladimir and Egiazarian, Karen and Member, Senior` vs remote=`Kostadin Dabov and Alessandro Foi and Vladimir Katkovnik and Karen Egiazarian` — author verdict=PARTIAL_MATCH -- 5 local author(s) vs 4 remote -- different count

## Dada2021

- Source of remote metadata: `crossref:doi`
- **title** (LOW): local=`Computational Molecular Magnetic Resonance Imaging for Neuro-oncology` vs remote=`Fundamental Physics of Nuclear Magnetic Resonance` — titles substantially different -- possible wrong match

## Darling1957

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1214/aoms/1177706788` — DOI available but missing locally
- **publisher** (MEDIUM): local=`(missing)` vs remote=`Institute of Mathematical Statistics` — missing locally

## Das2018

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Das2018a

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Das2018b

- Source of remote metadata: `crossref:doi`
- **number_format** (LOW): local=`December 2017` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)

## Dauphin2014

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Dawid1982

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Daxberger2021

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## DeAvilaBelbute-Peres2023

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## DeGraaf2007

- Source of remote metadata: `crossref:doi`
- **title** (LOW): local=`In Vivo NMR Spectroscopy: Principles and Techniques` vs remote=`In Vivo NMR Spectroscopy` — titles substantially different -- possible wrong match

## DeGraaf2018

- Source of remote metadata: `crossref:doi`
- **title** (LOW): local=`In Vivo NMR Spectroscopy: Principles and Techniques` vs remote=`In Vivo NMR Spectroscopy` — titles substantially different -- possible wrong match
- **author** (MEDIUM): local=`de Graaf, Robin A.` vs remote=`Robin A. Graaf` — author verdict=PARTIAL_MATCH -- author 1: local="de Graaf, Robin A." vs remote="Robin A. Graaf" (surname differs: "de graaf" vs "graaf")

## DeGroot1983

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.2307/2987588` — DOI available but missing locally
- **journal** (MEDIUM): local=`Journal of the Royal Statistical Society` vs remote=`The Statistician` — mismatch
- **number** (MEDIUM): local=`1` vs remote=`1/2` — mismatch
- **pages** (MEDIUM): local=`12--22` vs remote=`12` — mismatch
- **publisher** (MEDIUM): local=`(missing)` vs remote=`JSTOR` — missing locally

## Deelchand2017

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Deelchand, Dinesh K and Kantarci, Kejal` vs remote=`Dinesh K. Deelchand and Kejal Kantarci and Gülin Öz` — author verdict=PARTIAL_MATCH -- 2 local author(s) vs 3 remote -- different count

## Dehghani2023

- Source of remote metadata: `crossref:doi`
- **address** (LOW): local=`(missing)` vs remote=`(none found)` — conference city missing -- add the city (or 'Virtual' if held remotely) via apply_decision.py
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Delorme2011

- Source of remote metadata: `crossref:doi`
- **title** (LOW): local=`CT-gesteuerte Punktionen und Drainagen (EN) CT-Guided Biopsies and Drainage` vs remote=`CT-gesteuerte Punktionen und Drainagen` — titles substantially different -- possible wrong match
- **author** (LOW): local=`Delorme, S and Diederich, S and Kainberger, F and Reimer, P and Reith, W and Uhl, M` vs remote=`I. Scheppers and D. Wollschläger` — author verdict=MISMATCH -- 6 local author(s) vs 2 remote -- different count

## Devos2004

- Source of remote metadata: `crossref:doi`
- **isbn_format** (LOW): local=`1090-7807 (Print)\n1090-7807 (Linking)` vs remote=`(none found)` — isbn contains hyphens/spaces but isn't a single clean ISBN/ISSN once stripped (multiple values, '(Print)'/'(Electronic)'/'(Linking)' annotations, or similar) -- review manually rather than risk mangling it

## Dias2024

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Dias, Gabriel and Pommot, Rodrigo and Oliveira, Mateus and Ueda, Lucas and Dertkigil, Sergio and Costa, Paula D P and Shamaei, Amirmohammad and Bugler, Hanna and Souza, Roberto and Harris, Ashley and Rittner, Leticia` vs remote=`Gabriel Dias and Rodrigo Pommot Berto and Mateus Oliveira and Lucas Ueda and Sergio Dertkigil and Paula D.P. Costa and Amirmohammad Shamaei and Hanna Bugler and Roberto Souza and Ashley Harris and Leticia Rittner` — author verdict=PARTIAL_MATCH -- author 2: local="Pommot, Rodrigo" vs remote="Rodrigo Pommot Berto" (surname differs: "pommot" vs "berto")

## Diaz2019

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Diaz, Raul and Marathe, Amit` vs remote=`Raúl Díaz and Amit Marathe` — author verdict=PARTIAL_MATCH -- author 1: local="Diaz, Raul" vs remote="Raúl Díaz" (surname differs: "diaz" vs "díaz")

## Didwania2025

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Domor2024

- Source of remote metadata: `crossref:doi`
- **number_format** (LOW): local=`October` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)
- **title** (MEDIUM): local=`Informatics in Medicine Unlocked A survey of explainable artificial intelligence in healthcare : Concepts , applications , and challenges` vs remote=`A survey of explainable artificial intelligence in healthcare: Concepts, applications, and challenges` — titles differ beyond formatting
- **author** (MEDIUM): local=`Domor, Ibomoiye and Obaido, George and Jere, Nobert and Mienye, Ebikella and Aruleba, Kehinde and Douglas, Ikiomoye and Ogbuokiri, Blessing` vs remote=`Ibomoiye Domor Mienye and George Obaido and Nobert Jere and Ebikella Mienye and Kehinde Aruleba and Ikiomoye Douglas Emmanuel and Blessing Ogbuokiri` — author verdict=PARTIAL_MATCH -- author 1: local="Domor, Ibomoiye" vs remote="Ibomoiye Domor Mienye" (surname differs: "domor" vs "mienye"); author 6: local="Douglas, Ikiomoye" vs remote="Ikiomoye Douglas Emmanuel" (surname differs: "douglas" vs "emmanuel")

## Donahue2016

- Source of remote metadata: `crossref:doi`
- **title** (LOW): local=`Adversarial Feature Learning` vs remote=`Wide-field, high-resolution Fourier ptychographic microscopy` — titles substantially different -- possible wrong match
- **author** (MEDIUM): local=`Donahue, Jeff and Kr{\"{a}}henb{\"{u}}hl, Philipp and Darrell, Trevor` vs remote=`Guoan Zheng and Roarke Horstmeyer and Changhuei Yang` — author verdict=PARTIAL_MATCH -- author 1: local="Donahue, Jeff" vs remote="Guoan Zheng" (surname differs: "donahue" vs "zheng"); author 2: local="Krähenbühl, Philipp" vs remote="Roarke Horstmeyer" (surname differs: "krähenbühl" vs "horstmeyer"); author 3: local="Darrell, Trevor" vs remote="Changhuei Yang" (surname differs: "darrell" vs "yang")

## Dong2025

- Source of remote metadata: `crossref:doi`
- **number_format** (LOW): local=`June 2024` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)

## Donner2013

- Source of remote metadata: `crossref:doi`
- **volume_format** (LOW): local=`7766 LNCS` vs remote=`(none found)` — volume is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)

## Dosovitskiy2021

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Duchi2011

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Dugas2000

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Dziadosz2023

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Dziadosz, Martyna and Kreis, Roland and Rizzo, Rudy and Kyathanahally, Sreenath P` vs remote=`Martyna Dziadosz and Rudy Rizzo and Sreenath P. Kyathanahally and Roland Kreis` — author verdict=PARTIAL_MATCH -- author 2: local="Kreis, Roland" vs remote="Rudy Rizzo" (surname differs: "kreis" vs "rizzo"); author 3: local="Rizzo, Rudy" vs remote="Sreenath P. Kyathanahally" (surname differs: "rizzo" vs "kyathanahally"); author 4: local="Kyathanahally, Sreenath P" vs remote="Roland Kreis" (surname differs: "kyathanahally" vs "kreis")

## Ebel2005

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1002/mrm.20367` — DOI available but missing locally
- **journal** (MEDIUM): local=`Magnetic Resonance in Medicine: An Official Journal of the International Society for Magnetic Resonance in Medicine` vs remote=`Magnetic Resonance in Medicine` — mismatch
- **publisher** (MEDIUM): local=`Wiley Online Library` vs remote=`Wiley` — mismatch

## Edminister1984

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Eilers1996

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1214/ss/1038425655` — DOI available but missing locally
- **journal** (MEDIUM): local=`Statistical science` vs remote=`Statistical Science` — mismatch

## Elster2016

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Eo2018

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Eo, Taejoon and Jun, Yohan and Kim, Taeseong and Jang, Jinseong and Hwang, Dosik` vs remote=`Taejoon Eo and Yohan Jun and Taeseong Kim and Jinseong Jang and Ho‐Joon Lee and Dosik Hwang` — author verdict=PARTIAL_MATCH -- 5 local author(s) vs 6 remote -- different count

## Escalup2026

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`{de Escalup}, Aurore {Sajust} de Bergues and Lecler, Augustin and Poirion, {\'{E}}milie and Papeix, Caroline and Deschamps, Romain and Milea, Dan and Savatovsky, Julien and Duron, Lo{\:{i}}c and O'Shaughnessy, Emma` vs remote=`Aurore Sajust de Bergues de Escalup and Augustin Lecler and Émilie Poirion and Caroline Papeix and Romain Deschamps and Dan Milea and Julien Savatovsky and Loïc Duron and Emma O’Shaughnessy` — author verdict=PARTIAL_MATCH -- author 9: local="O'Shaughnessy, Emma" vs remote="Emma O’Shaughnessy" (surname differs: "o'shaughnessy" vs "o’shaughnessy")

## Fabian2021

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Fagerland2009

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Faizy2020

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Faizy, Tobias D. and Thaler, Christian and Broocks, Gabriel and Flot\texttrademark{}ann, Fabian and Leischner, Hannes and Kniep, Helge and Nawabi, Jawed and Sch{\"{o}}n, Gerhard and Stellmann, Jan-Patrick and Kemmling, Ndr{\'{e}} and Reddy, Ravinder and Heit, Jeremy J. and Fiehler, Jens and Kumar, Dushyant and Hanning, Uta` vs remote=`Tobias D. Faizy and Christian Thaler and Gabriel Broocks and Fabian Flottmann and Hannes Leischner and Helge Kniep and Jawed Nawabi and Gerhard Schön and Jan-Patrick Stellmann and André Kemmling and Ravinder Reddy and Jeremy J. Heit and Jens Fiehler and Dushyant Kumar and Uta Hanning` — author verdict=PARTIAL_MATCH -- author 4: local="Flot\texttrademarkann, Fabian" vs remote="Fabian Flottmann" (surname differs: "flot\texttrademarkann" vs "flottmann"); author 10: local="Kemmling, Ndré" vs remote="André Kemmling" (given-name initials differ: n vs a)

## Fang2023

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Farnia

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Feng2021

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Feng, Di and Haase-Schutz, Christian and Rosenbaum, Lars and Hertlein, Heinz and Glaser, Claudius and Timm, Fabian and Wiesbeck, Werner and Die\texttrademark{}ayer, Klaus` vs remote=`Di Feng and Christian Haase-Schutz and Lars Rosenbaum and Heinz Hertlein and Claudius Glaser and Fabian Timm and Werner Wiesbeck and Klaus Dietmayer` — author verdict=PARTIAL_MATCH -- author 1: local="Feng, Di" vs remote="Di Feng" (surname differs: "feng" vs "di feng"); author 8: local="Die\texttrademarkayer, Klaus" vs remote="Klaus Dietmayer" (surname differs: "die\texttrademarkayer" vs "dietmayer")

## Fiedler2023

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1109/access.2023.3329685` — DOI available but missing locally
- **journal** (MEDIUM): local=`arXiv` vs remote=`IEEE Access` — mismatch
- **volume** (MEDIUM): local=`(missing)` vs remote=`11` — missing locally
- **pages** (MEDIUM): local=`1--10` vs remote=`123149-123160` — mismatch
- **publisher** (MEDIUM): local=`(missing)` vs remote=`IEEE` — missing locally

## Finn2015

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Fleischer2022

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Fong2019a

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Foret2021

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Gaeta2024

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Gaeta, Michele and Galletta, Karol and Cavallaro, Marco and Mormina, Enricomaria and Cannizzaro, Maria Teresa and Lanzafame, Ludovica Rosa Maria and D'Angelo, Tommaso and Blandino, Alfredo and Vinci, Sergio Lucio and Granata, Francesca` vs remote=`Michele Gaeta and Karol Galletta and Marco Cavallaro and Enricomaria Mormina and Maria Teresa Cannizzaro and Ludovica Rosa Maria Lanzafame and Tommaso D’Angelo and Alfredo Blandino and Sergio Lucio Vinci and Francesca Granata` — author verdict=PARTIAL_MATCH -- author 7: local="D'Angelo, Tommaso" vs remote="Tommaso D’Angelo" (surname differs: "d'angelo" vs "d’angelo")

## Gal2016

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Gal2016a

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Gani2022

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Gao2014

- Source of remote metadata: `crossref:doi`
- **number_format** (LOW): local=`6 SUPPL.` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)

## Gao2024

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Garg2020

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Garwood2001

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1006/jmre.2001.2340` — DOI available but missing locally
- **journal** (MEDIUM): local=`Journal of magnetic resonance` vs remote=`Journal of Magnetic Resonance` — mismatch
- **publisher** (MEDIUM): local=`Academic Press` vs remote=`Elsevier BV` — mismatch

## Gavin2019

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Geremia2013

- Source of remote metadata: `crossref:doi`
- **volume_format** (LOW): local=`7766 LNCS` vs remote=`(none found)` — volume is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)
- **author** (MEDIUM): local=`Geremia, Ezequiel and Menze, Bjoern H. and Prastawa, Marcel and Weber, M. A. and Criminisi, Antonio and Ayache, Nicholas` vs remote=`Ezequiel Geremia and Bjoern H. Menze and Marcel Prastawa and M. -A. Weber and Antonio Criminisi and Nicholas Ayache` — author verdict=LIKELY_MATCH -- author 4: local="Weber, M. A." vs remote="M. -A. Weber" (given-name initials differ: ma vs m-)

## Gerthsen1982

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Ghafoorian2017

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Ghafoorian, Mohsen and Mehrtash, Alireza and Kapur, Tina and Karssemeijer, Nico and Marchiori, Elena and Pesteie, Mehran and Gut\texttrademark{}ann, Charles R G and de Leeuw, Frank-Erik and Tempany, Clare M and van Ginneken, Bram and Federov, Andriy and Abolmaesumi, Purang and Platel, Bram and {Wells III}, William M.` vs remote=`Mohsen Ghafoorian and Alireza Mehrtash and Tina Kapur and Nico Karssemeijer and Elena Marchiori and Mehran Pesteie and Charles R. G. Guttmann and Frank-Erik de Leeuw and Clare M. Tempany and Bram van Ginneken and Andriy Fedorov and Purang Abolmaesumi and Bram Platel and William M. Wells` — author verdict=PARTIAL_MATCH -- author 7: local="Gut\texttrademarkann, Charles R G" vs remote="Charles R. G. Guttmann" (surname differs: "gut\texttrademarkann" vs "guttmann"); author 11: local="Federov, Andriy" vs remote="Andriy Fedorov" (surname differs: "federov" vs "fedorov"); author 14: local="Wells III, William M." vs remote="William M. Wells" (surname differs: "wells iii" vs "wells")

## Ghiasi2018

- Source of remote metadata: `crossref:doi`
- **number_format** (LOW): local=`NeurIPS` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)
- **venue_name** (LOW): local=`Advances in Neural Information Processing Systems` vs remote=`(none found)` — recognized venue (NEURIPS) but no ordinal number ('34th') found in the booktitle to build the canonical 'Proceedings of the Nth ...' form -- look up the correct ordinal and fill in manually
- **address** (LOW): local=`(missing)` vs remote=`(none found)` — conference city missing -- add the city (or 'Virtual' if held remotely) via apply_decision.py
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Ghoshal2021

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Ghoshal, Biraja and Tucker, Allan and Sanghera, Bal and {Lup Wong}, Wai` vs remote=`Biraja Ghoshal and Allan Tucker and Bal Sanghera and Wai Lup Wong` — author verdict=PARTIAL_MATCH -- author 4: local="Lup Wong, Wai" vs remote="Wai Lup Wong" (surname differs: "lup wong" vs "wong")

## Glorot2010

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Golatkar2018

- Source of remote metadata: `crossref:doi`
- **volume_format** (LOW): local=`10882 LNCS` vs remote=`(none found)` — volume is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Goodfellow2014

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1007/978-3-658-40442-0_9` — DOI available but missing locally
- **author** (LOW): local=`Goodfellow, Ian J and Pouget-Abadie, Jean and Mirza, Mehdi and Xu, Bing and Warde-Farley, David and Ozair, Sherjil and Courville, Aaron and Bengio, Yoshua` vs remote=`Raphael Labaca-Castro` — author verdict=MISMATCH -- 8 local author(s) vs 1 remote -- different count
- **year** (MEDIUM): local=`2014` vs remote=`2023` — mismatch
- **journal** (MEDIUM): local=`Proceedings of the 28th International Conference on Neural Information Processing Systems` vs remote=`Proceedings of the Machine Learning under Malware Attack` — mismatch
- **pages** (MEDIUM): local=`1--9` vs remote=`73-76` — mismatch
- **publisher** (MEDIUM): local=`OpenReview.net` vs remote=`Springer Fachmedien Wiesbaden` — mismatch

## Goodfellow2015

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Goodfellow2016

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Goodwin1999

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1016/s0169-2070(99)00007-2` — DOI available but missing locally
- **publisher** (MEDIUM): local=`(missing)` vs remote=`Elsevier BV` — missing locally

## Gorlitz2007

- Source of remote metadata: `crossref:doi`
- **title** (LOW): local=`Semi-supervised Tumor Detection in Magnetic Resonance Spectroscopic Images Using Discriminative Random Fields` vs remote=`Single-cell and metagenomic analyses indicate a fermentative and saccharolytic lifestyle for members of the OP9 lineage` — titles substantially different -- possible wrong match
- **author** (LOW): local=`G{\"{o}}rlitz, L and Menze, Bjoern and Weber, M and Kelm, B. Michael and Hamprecht, Fred` vs remote=`Jeremy A. Dodsworth and Paul C. Blainey and Senthil K. Murugapiran and Wesley D. Swingley and Christian A. Ross and Susannah G. Tringe and Patrick S. G. Chain and Matthew B. Scholz and Chien-Chi Lo and Jason Raymond and Stephen R. Quake and Brian P. Hedlund` — author verdict=MISMATCH -- 5 local author(s) vs 12 remote -- different count

## Goryawala2020

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1016/j.mri.2020.04.013` — DOI available but missing locally
- **journal** (MEDIUM): local=`Magnetic resonance imaging` vs remote=`Magnetic Resonance Imaging` — mismatch
- **publisher** (MEDIUM): local=`Elsevier` vs remote=`Elsevier BV` — mismatch

## Gosset1908

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Gosset, William Sealy` vs remote=`Student` — author verdict=PARTIAL_MATCH -- author 1: local="Gosset, William Sealy" vs remote="Student" (surname differs: "gosset" vs "student")

## Govindaraju2015

- Source of remote metadata: `crossref:doi`
- **title** (LOW): local=`Corrigendum: Proton NMR chemical shifts and coupling constants for brain metabolites` vs remote=`Corrigendum: Proton NMR chemical shifts and coupling constants for brain metabolites. Govindaraju V, Young K, Maudsley AA, NMR Biomed. 2000; 13: 129–153` — titles substantially different -- possible wrong match
- **author** (MEDIUM): local=`Govindaraju, Varanavasi and Young, Karl and Maudsley, Andrew A` vs remote=`Varan Govind and Karl Young and Andrew A. Maudsley` — author verdict=PARTIAL_MATCH -- author 1: local="Govindaraju, Varanavasi" vs remote="Varan Govind" (surname differs: "govindaraju" vs "govind")

## Griffiths2008

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Griffiths, David` vs remote=`Tsukasa TADA` — author verdict=PARTIAL_MATCH -- author 1: local="Griffiths, David" vs remote="Tsukasa TADA" (surname differs: "griffiths" vs "tada")

## Griffiths2014

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1007/978-1-4612-2356-6_1` — DOI available but missing locally
- **author** (MEDIUM): local=`Griffiths, David J.` vs remote=`James Blake Westgard` — author verdict=PARTIAL_MATCH -- author 1: local="Griffiths, David J." vs remote="James Blake Westgard" (surname differs: "griffiths" vs "westgard")
- **year** (MEDIUM): local=`2014` vs remote=`1997` — mismatch
- **journal** (MEDIUM): local=`(missing)` vs remote=`Electrodynamics: A Concise Introduction` — missing locally
- **pages** (MEDIUM): local=`(missing)` vs remote=`1-69` — missing locally
- **publisher** (MEDIUM): local=`Pearson Education UK` vs remote=`Springer New York` — mismatch

## Griffiths2014a

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Grill2020

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Gu2020

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Gu2022

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Gu2023

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Gu2024

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Guberman2016

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Gudmundson2023

- Source of remote metadata: `crossref:doi`
- **number_format** (LOW): local=`July` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)
- **author** (MEDIUM): local=`Gudmundson, Aaron T and Koo, Annie and Virovka, Anna and Amirault, Alyssa L and Soo, Madelene and Cho, Jocelyn H and Oeltzschner, Georg and Edden, Richard A E and Stark, Craig E L and Brain, Functional` vs remote=`Aaron T. Gudmundson and Annie Koo and Anna Virovka and Alyssa L. Amirault and Madelene Soo and Jocelyn H. Cho and Georg Oeltzschner and Richard A.E. Edden and Craig E.L. Stark` — author verdict=PARTIAL_MATCH -- 10 local author(s) vs 9 remote -- different count

## Gudmundson2023a

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Gudmundson, Aaron T. and Davies-Jenkins, Christopher W. and {\"{O}}zdemir, \.{I}pek and Murali-Manohar, Saipavitra and Z{\"{o}}llner, Helge J. and Song, Yulu and Hupfeld, Kathleen E. and Schnitzlerc, Alfons and Oeltzschner, Georg and Stark, Craig E. L. and Edden, Richard A. E.` vs remote=`Aaron T. Gudmundson and Christopher W. Davies-Jenkins and İpek Özdemir and Saipavitra Murali-Manohar and Helge J. Zöllner and Yulu Song and Kathleen E. Hupfeld and Alfons Schnitzler and Georg Oeltzschner and Craig E. L. Stark and Richard A. E. Edden` — author verdict=PARTIAL_MATCH -- author 8: local="Schnitzlerc, Alfons" vs remote="Alfons Schnitzler" (surname differs: "schnitzlerc" vs "schnitzler")

## Gui2024

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Gui, Jie and Member, Senior and Chen, Tuo and Zhang, Jing and Member, Senior and Cao, Qiong` vs remote=`Jie Gui and Tuo Chen and Jing Zhang and Qiong Cao and Zhenan Sun and Hao Luo and Dacheng Tao` — author verdict=PARTIAL_MATCH -- 6 local author(s) vs 7 remote -- different count

## Gulrajani2017

- Source of remote metadata: `none`
- **address** (LOW): local=`(missing)` vs remote=`(none found)` — conference city missing -- add the city (or 'Virtual' if held remotely) via apply_decision.py
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Guo1996

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Guo2017

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Gupta2023

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Guyon2003

- Source of remote metadata: `crossref:doi`
- **title** (LOW): local=`An Introduction to Variable and Feature Selection` vs remote=`Support vector machines in water quality management` — titles substantially different -- possible wrong match
- **author** (LOW): local=`Guyon, Isabelle and Elisseeff, Andr{\'{e}}` vs remote=`Kunwar P. Singh and Nikita Basant and Shikha Gupta` — author verdict=MISMATCH -- 2 local author(s) vs 3 remote -- different count

## Haacke1999

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Haase1987

- Source of remote metadata: `none`
- **address** (LOW): local=`(missing)` vs remote=`(none found)` — conference city missing -- add the city (or 'Virtual' if held remotely) via apply_decision.py
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Hadsell2006

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1109/cvpr.2006.100` — DOI available but missing locally
- **journal** (MEDIUM): local=`Proceedings of the 19th IEEE Conference on Computer Vision and Pattern Recognition` vs remote=`Proceedings of the 2006 IEEE Computer Society Conference on Computer Vision and Pattern Recognition - Volume 2 (CVPR'06)` — mismatch
- **volume** (MEDIUM): local=`(missing)` vs remote=`2` — missing locally
- **pages** (MEDIUM): local=`(missing)` vs remote=`1735-1742` — missing locally

## Hahn1950

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1093/oso/9780198504818.003.0004` — DOI available but missing locally
- **author** (MEDIUM): local=`Hahn, E L` vs remote=`Ray Freeman` — author verdict=PARTIAL_MATCH -- author 1: local="Hahn, E L" vs remote="Ray Freeman" (surname differs: "hahn" vs "freeman")
- **year** (MEDIUM): local=`1950` vs remote=`1998` — mismatch
- **journal** (MEDIUM): local=`Phys Rev Lett` vs remote=`Spin Choreography` — mismatch
- **pages** (MEDIUM): local=`580--594` vs remote=`108-142` — mismatch
- **publisher** (MEDIUM): local=`(missing)` vs remote=`Oxford University PressOxford` — missing locally

## Hahn1991

- Source of remote metadata: `crossref:doi`
- **title** (LOW): local=`Statistical Intervals: A Guide for Practitioners` vs remote=`Statistical Intervals` — titles substantially different -- possible wrong match

## Hao2022

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Harris2002

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Harris, Robin K. and Becker, Edwin D. and {Cabral De Menezes}, Sonia M. and Goodfellow, Robin and Granger, Pierre` vs remote=`Robin K. Harris and Edwin D. Becker and Sonia M. Cabral De Menezes and Robin Goodfellow and Pierre Granger` — author verdict=PARTIAL_MATCH -- author 3: local="Cabral De Menezes, Sonia M." vs remote="Sonia M. Cabral De Menezes" (surname differs: "cabral de menezes" vs "de menezes")

## Harrison2025

- Source of remote metadata: `crossref:doi`
- **title** (MEDIUM): local=`Representation is Power: Traditional, Hybrid, and Digital Recrui\texttrademark{}ent Results from a Non-randomized Clinical Trial Engaging Adolescents` vs remote=`Representation is power: traditional, hybrid, and digital recruitment results from a non-randomized clinical trial engaging adolescents` — titles differ beyond formatting

## Hatamizadeh2022

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1109/wacv51458.2022.00181` — DOI available but missing locally
- **journal** (MEDIUM): local=`Proceedings of the IEEE/CVF Winter Conference on Applications of Computer Vision` vs remote=`Proceedings of the 2022 IEEE/CVF Winter Conference on Applications of Computer Vision` — mismatch

## He2019

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## He2020

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.20944/preprints202501.0668.v1` — DOI available but missing locally
- **author** (LOW): local=`He, Kaiming and Fan, Haoqi and Wu, Yuxin and Xie, Saining and Girshick, Ross` vs remote=`Ebou A Sowe` — author verdict=MISMATCH -- 5 local author(s) vs 1 remote -- different count
- **year** (MEDIUM): local=`2020` vs remote=`2025` — mismatch
- **publisher** (MEDIUM): local=`OpenReview.net` vs remote=`MDPI AG` — mismatch

## Heinzer-schweizer2010

- Source of remote metadata: `crossref:doi`
- **number_format** (LOW): local=`October 2009` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)
- **author** (MEDIUM): local=`Heinzer-schweizer, S and Zanche, N De and Pavan, M and Mens, G` vs remote=`S. Heinzer‐Schweizer and N. De Zanche and M. Pavan and G. Mens and U. Sturzenegger and A. Henning and P. Boesiger` — author verdict=PARTIAL_MATCH -- 4 local author(s) vs 7 remote -- different count

## Hendrycks2016

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Hendrycks2017

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Hendrycks2020

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Hennig1991

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1002/cmr.1820030302` — DOI available but missing locally
- **publisher** (MEDIUM): local=`(missing)` vs remote=`Wiley` — missing locally

## Henry1997

- Source of remote metadata: `crossref:doi`
- **number_format** (LOW): local=`2 I` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)

## Hetherington1994

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1002/mrm.1910320504` — DOI available but missing locally
- **volume** (MEDIUM): local=`(missing)` vs remote=`32` — missing locally
- **number** (MEDIUM): local=`(missing)` vs remote=`5` — missing locally
- **pages** (MEDIUM): local=`(missing)` vs remote=`565-571` — missing locally
- **publisher** (MEDIUM): local=`(missing)` vs remote=`Wiley` — missing locally

## Heusel2017

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.18034/ajase.v8i1.9` — DOI available but missing locally
- **author** (LOW): local=`Heusel, Martin and Ramsauer, Hubert and Unterthiner, Thomas and Nessler, Bernhard and Hochreiter, Sepp` vs remote=`Naresh Babu Bynagari` — author verdict=MISMATCH -- 5 local author(s) vs 1 remote -- different count
- **year** (MEDIUM): local=`2017` vs remote=`2019` — mismatch
- **journal** (MEDIUM): local=`(missing)` vs remote=`Asian Journal of Applied Science and Engineering` — missing locally
- **volume** (MEDIUM): local=`(missing)` vs remote=`8` — missing locally
- **number** (MEDIUM): local=`Nips` vs remote=`1` — mismatch
- **pages** (MEDIUM): local=`(missing)` vs remote=`25-34` — missing locally
- **publisher** (MEDIUM): local=`(missing)` vs remote=`ABC Journals` — missing locally

## Hinton2012

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Ho2016

- Source of remote metadata: `crossref:doi`
- **title** (LOW): local=`Generative Adversarial Imitation Learning` vs remote=`A survey on feature selection methods` — titles substantially different -- possible wrong match
- **author** (MEDIUM): local=`Ho, Jonathan and Ermon, Stefano` vs remote=`Girish Chandrashekar and Ferat Sahin` — author verdict=PARTIAL_MATCH -- author 1: local="Ho, Jonathan" vs remote="Girish Chandrashekar" (surname differs: "ho" vs "chandrashekar"); author 2: local="Ermon, Stefano" vs remote="Ferat Sahin" (surname differs: "ermon" vs "sahin")

## Ho2019

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Holm1979

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Hornak2019

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Hornemann2006

- Source of remote metadata: `crossref:doi`
- **isbn_format** (LOW): local=`0021-9258 (Print)\r0021-9258 (Linking)` vs remote=`(none found)` — isbn contains hyphens/spaces but isn't a single clean ISBN/ISSN once stripped (multiple values, '(Print)'/'(Electronic)'/'(Linking)' annotations, or similar) -- review manually rather than risk mangling it

## Hou2019

- Source of remote metadata: `crossref:doi`
- **address** (LOW): local=`(missing)` vs remote=`(none found)` — conference city missing -- add the city (or 'Virtual' if held remotely) via apply_decision.py

## Hou2022

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Hou, Yuanyuan and Wang, Shiyu and Bai, Bing and {Stephen Chan}, H. C. and Yuan, Shuguang` vs remote=`Yuanyuan Hou and Shiyu Wang and Bing Bai and H. C. Stephen Chan and Shuguang Yuan` — author verdict=PARTIAL_MATCH -- author 4: local="Stephen Chan, H. C." vs remote="H. C. Stephen Chan" (surname differs: "stephen chan" vs "chan")

## Hu2025

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Huang2018

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1109/cvpr.2018.00089` — DOI available but missing locally
- **journal** (MEDIUM): local=`Conference on Computer Vision and Pattern Recognition` vs remote=`2018 IEEE/CVF Conference on Computer Vision and Pattern Recognition` — mismatch
- **publisher** (MEDIUM): local=`(missing)` vs remote=`IEEE` — missing locally

## Hui2021

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Hui, Steve C.N. and Mikkelsen, Mark and Z{\"{o}}llner, Helge J. and Ahluwalia, Vishwadeep and Alcauter, Sarael and Baltusis, Laima and Barany, Deborah A. and Barlow, Laura R. and Becker, Robert and Berman, Jeffrey I. and Berrington, Adam and Bhattacharyya, Pallab K. and Blicher, Jakob Udby and Bogner, Wolfgang and Brown, Mark S. and Calhoun, Vince D. and Castillo, Ryan and Cecil, Kim M. and Choi, Yeo Bi and Chu, Winnie C.W. and Clarke, William T. and Craven, Alexander R. and Cuypers, Koen and Dacko, Michael and de la Fuente-Sandoval, Camilo and Desmond, Patricia and Domagalik, Aleksandra and Dumont, Julien and Duncan, Niall W. and Dydak, Ulrike and Dyke, Katherine and Edmondson, David A. and Ende, Gabriele and Ersland, Lars and Evans, C. John and Fermin, Alan S.R. and Ferretti, Antonio and Fillmer, Ariane and Gong, Tao and Greenhouse, Ian and Grist, James T. and Gu, Meng and Harris, Ashley D. and Hat, Katarzyna and Heba, Stefanie and Heckova, Eva and Hegarty, John P. and Heise, Kirstin Friederike and Honda, Shiori and Jacobson, Aaron and Jansen, Jacobus F.A. and Jenkins, Christopher W. and Johnston, Stephen J. and Juchem, Christoph and Kangarlu, Alayar and Kerr, Adam B. and Landheer, Karl and Lange, Thomas and Lee, Phil and Levendovszky, Swati Rane and Limperopoulos, Catherine and Liu, Feng and Lloyd, William and Lythgoe, David J. and Machizawa, Maro G. and MacMillan, Erin L. and Maddock, Richard J. and Manzhurtsev, Andrei V. and Martinez-Gudino, Mar{\'{i}}a L. and Miller, Jack J. and Mirzakhanian, Heline and Moreno-Ortega, Marta and Mullins, Paul G. and Nakajima, Shinichiro and Near, Jamie and Noeske, Ralph and Nordh{\o}y, Wibeke and Oeltzschner, Georg and Osorio-Duran, Raul and Otaduy, Maria C.G. and Pasaye, Erick H. and Peeters, Ronald and Peltier, Scott J. and Pilatus, Ulrich and Polomac, Nenad and Porges, Eric C. and Pradhan, Subechhya and Prisciandaro, James Joseph and Puts, Nicolaas A. and Rae, Caroline D. and Reyes-Madrigal, Francisco and Roberts, Timothy P.L. and Robertson, Caroline E. and Rosenberg, Jens T. and Rotaru, Diana Georgiana and {O'Gorman Tuura}, Ruth L. and Saleh, Muhammad G. and Sandberg, Kristian and Sangill, Ryan and Schembri, Keith and Schrantee, Anouk and Semenova, Natalia A. and Singel, Debra and Sitnikov, Rouslan and Smith, Jolinda and Song, Yulu and Stark, Craig and Stoffers, Diederick and Swinnen, Stephan P. and Tain, Rongwen and Tanase, Costin and Tapper, Sofie and Tegenthoff, Martin and Thiel, Thomas and Thioux, Marc and Truong, Peter and van Dijk, Pim and Vella, Nolan and Vidyasagar, Rishma and Vovk, Andrej and Wang, Guangbin and Westlye, Lars T. and Wilbur, Timothy K. and Willoughby, William R. and Wilson, Martin and Wittsack, Hans J{\"{o}}rg and Woods, Adam J. and Wu, Yen Chien and Xu, Junqian and Lopez, Maria Yanez and Yeung, David K.W. and Zhao, Qun and Zhou, Xiaopeng and Zupan, Gasper and Edden, Richard A.E.` vs remote=`Steve C.N. Hui and Mark Mikkelsen and Helge J. Zöllner and Vishwadeep Ahluwalia and Sarael Alcauter and Laima Baltusis and Deborah A. Barany and Laura R. Barlow and Robert Becker and Jeffrey I. Berman and Adam Berrington and Pallab K. Bhattacharyya and Jakob Udby Blicher and Wolfgang Bogner and Mark S. Brown and Vince D. Calhoun and Ryan Castillo and Kim M. Cecil and Yeo Bi Choi and Winnie C.W. Chu and William T. Clarke and Alexander R. Craven and Koen Cuypers and Michael Dacko and Camilo de la Fuente-Sandoval and Patricia Desmond and Aleksandra Domagalik and Julien Dumont and Niall W. Duncan and Ulrike Dydak and Katherine Dyke and David A. Edmondson and Gabriele Ende and Lars Ersland and C. John Evans and Alan S.R. Fermin and Antonio Ferretti and Ariane Fillmer and Tao Gong and Ian Greenhouse and James T. Grist and Meng Gu and Ashley D. Harris and Katarzyna Hat and Stefanie Heba and Eva Heckova and John P. Hegarty and Kirstin-Friederike Heise and Shiori Honda and Aaron Jacobson and Jacobus F.A. Jansen and Christopher W. Jenkins and Stephen J. Johnston and Christoph Juchem and Alayar Kangarlu and Adam B. Kerr and Karl Landheer and Thomas Lange and Phil Lee and Swati Rane Levendovszky and Catherine Limperopoulos and Feng Liu and William Lloyd and David J. Lythgoe and Maro G. Machizawa and Erin L. MacMillan and Richard J. Maddock and Andrei V. Manzhurtsev and María L. Martinez-Gudino and Jack J. Miller and Heline Mirzakhanian and Marta Moreno-Ortega and Paul G. Mullins and Shinichiro Nakajima and Jamie Near and Ralph Noeske and Wibeke Nordhøy and Georg Oeltzschner and Raul Osorio-Duran and Maria C.G. Otaduy and Erick H. Pasaye and Ronald Peeters and Scott J. Peltier and Ulrich Pilatus and Nenad Polomac and Eric C. Porges and Subechhya Pradhan and James Joseph Prisciandaro and Nicolaas A Puts and Caroline D. Rae and Francisco Reyes-Madrigal and Timothy P.L. Roberts and Caroline E. Robertson and Jens T. Rosenberg and Diana-Georgiana Rotaru and Ruth L O'Gorman Tuura and Muhammad G. Saleh and Kristian Sandberg and Ryan Sangill and Keith Schembri and Anouk Schrantee and Natalia A. Semenova and Debra Singel and Rouslan Sitnikov and Jolinda Smith and Yulu Song and Craig Stark and Diederick Stoffers and Stephan P. Swinnen and Rongwen Tain and Costin Tanase and Sofie Tapper and Martin Tegenthoff and Thomas Thiel and Marc Thioux and Peter Truong and Pim van Dijk and Nolan Vella and Rishma Vidyasagar and Andrej Vovk and Guangbin Wang and Lars T. Westlye and Timothy K. Wilbur and William R. Willoughby and Martin Wilson and Hans-Jörg Wittsack and Adam J. Woods and Yen-Chien Wu and Junqian Xu and Maria Yanez Lopez and David K.W. Yeung and Qun Zhao and Xiaopeng Zhou and Gasper Zupan and Richard A.E. Edden` — author verdict=PARTIAL_MATCH -- author 77: local="Nordh\oy, Wibeke" vs remote="Wibeke Nordhøy" (surname differs: "nordh\oy" vs "nordhøy"); author 96: local="O'Gorman Tuura, Ruth L." vs remote="Ruth L O'Gorman Tuura" (surname differs: "o'gorman tuura" vs "tuura")

## Hunjan2003

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Igwe2025

- Source of remote metadata: `crossref:doi`
- **number_format** (LOW): local=`August 2024` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)

## Igwe2026

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1109/isbi61048.2026.11515651` — DOI available but missing locally
- **journal** (MEDIUM): local=`Proceedings of the 23rd IEEE International Symposium on Biomedical Imaging` vs remote=`Proceedings of the 2026 IEEE 23rd International Symposium on Biomedical Imaging` — mismatch

## Ioffe2015

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Izmailov2018

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Jackson1998

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Jaderberg2015

- Source of remote metadata: `crossref:doi`
- **venue_name** (LOW): local=`Advances in Neural Information Processing Systems` vs remote=`(none found)` — recognized venue (NEURIPS) but no ordinal number ('34th') found in the booktitle to build the canonical 'Proceedings of the Nth ...' form -- look up the correct ordinal and fill in manually
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Jaderberg2017

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Jalbert2017

- Source of remote metadata: `crossref:doi`
- **number_format** (LOW): local=`June 2016` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)

## Jang2017

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Jang2021

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Jang, Joon and Hun, Hyeong and Park, Ji-ae and Kim, Hyeonjin` vs remote=`Joon Jang and Hyeong Hun Lee and Ji-Ae Park and Hyeonjin Kim` — author verdict=PARTIAL_MATCH -- author 2: local="Hun, Hyeong" vs remote="Hyeong Hun Lee" (surname differs: "hun" vs "lee")

## Jay2017

- Source of remote metadata: `crossref:query`
- **isbn_format** (LOW): local=`1940-6029 (Electronic)` vs remote=`(none found)` — isbn contains hyphens/spaces but isn't a single clean ISBN/ISSN once stripped (multiple values, '(Print)'/'(Electronic)'/'(Linking)' annotations, or similar) -- review manually rather than risk mangling it
- **address** (LOW): local=`(missing)` vs remote=`(none found)` — conference city missing -- add the city (or 'Virtual' if held remotely) via apply_decision.py
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1109/iccv.2017.244` — DOI available but missing locally
- **author** (MEDIUM): local=`Jay, Florence and Renou, Jean-Pierre and Voinnet, Olivier and Navarro, Lionel` vs remote=`Jun-Yan Zhu and Taesung Park and Phillip Isola and Alexei A. Efros` — author verdict=PARTIAL_MATCH -- author 1: local="Jay, Florence" vs remote="Jun-Yan Zhu" (surname differs: "jay" vs "zhu"); author 2: local="Renou, Jean-Pierre" vs remote="Taesung Park" (surname differs: "renou" vs "park"); author 3: local="Voinnet, Olivier" vs remote="Phillip Isola" (surname differs: "voinnet" vs "isola"); author 4: local="Navarro, Lionel" vs remote="Alexei A. Efros" (surname differs: "navarro" vs "efros")
- **journal** (MEDIUM): local=`Proceedings of the IEEE international conference on computer vision` vs remote=`Proceedings of the 2017 IEEE International Conference on Computer Vision` — mismatch
- **pages** (MEDIUM): local=`183--202` vs remote=`2242-2251` — mismatch
- **publisher** (MEDIUM): local=`(missing)` vs remote=`IEEE` — missing locally

## Jelassi2022

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Jimenez-Del-Toro2016

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Jimenez-Mesa2023

- Source of remote metadata: `crossref:doi`
- **number_format** (LOW): local=`September 2022` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)

## Jiru2008

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Johnson2016

- Source of remote metadata: `crossref:doi`
- **address** (LOW): local=`(missing)` vs remote=`(none found)` — conference city missing -- add the city (or 'Virtual' if held remotely) via apply_decision.py

## Jolicoeur-Martineau2018

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Jolicoeur-martineau

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Jungo2019

- Source of remote metadata: `crossref:doi`
- **volume_format** (LOW): local=`11765 LNCS` vs remote=`(none found)` — volume is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)

## Justel1997

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1016/s0167-7152(97)00020-5` — DOI available but missing locally
- **title** (MEDIUM): local=`A multivariate Kolmogorov-Smimov test of goodness` vs remote=`A multivariate Kolmogorov-Smirnov test of goodness of fit` — titles differ beyond formatting
- **author** (MEDIUM): local=`Justel, Ana and Pefia, Daniel and Zamar, Rubrn` vs remote=`Ana Justel and Daniel Peña and Rubén Zamar` — author verdict=PARTIAL_MATCH -- author 2: local="Pefia, Daniel" vs remote="Daniel Peña" (surname differs: "pefia" vs "peña")
- **journal** (MEDIUM): local=`Statistics \& Probability Letters` vs remote=`Statistics & Probability Letters` — mismatch
- **number** (MEDIUM): local=`(missing)` vs remote=`3` — missing locally
- **publisher** (MEDIUM): local=`(missing)` vs remote=`Elsevier BV` — missing locally

## Kalantidis2020

- Source of remote metadata: `none`
- **volume_format** (LOW): local=`2020-Decem` vs remote=`(none found)` — volume is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)
- **number_format** (LOW): local=`NeurIPS` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Kaniewska2023

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1007/s00330-022-09151-1` — DOI available but missing locally
- **year** (MEDIUM): local=`2023` vs remote=`2022` — mismatch
- **number** (MEDIUM): local=`(missing)` vs remote=`3` — missing locally
- **publisher** (MEDIUM): local=`European Radiology` vs remote=`Springer Science and Business Media LLC` — mismatch

## Karras2017

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Karras2018

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1109/cvpr.2019.00453` — DOI available but missing locally
- **year** (MEDIUM): local=`2018` vs remote=`2019` — mismatch
- **journal** (MEDIUM): local=`arXiv` vs remote=`2019 IEEE/CVF Conference on Computer Vision and Pattern Recognition` — mismatch
- **pages** (MEDIUM): local=`(missing)` vs remote=`4396-4405` — missing locally
- **publisher** (MEDIUM): local=`(missing)` vs remote=`IEEE` — missing locally

## Kay1993

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1016/0967-0661(94)90195-3` — DOI available but missing locally
- **author** (MEDIUM): local=`Kay, Steven M.` vs remote=`K.Venkatesh Prasad` — author verdict=PARTIAL_MATCH -- author 1: local="Kay, Steven M." vs remote="K.Venkatesh Prasad" (surname differs: "kay" vs "prasad")
- **year** (MEDIUM): local=`1993` vs remote=`1994` — mismatch
- **journal** (MEDIUM): local=`(missing)` vs remote=`Control Engineering Practice` — missing locally
- **volume** (MEDIUM): local=`1` vs remote=`2` — mismatch
- **number** (MEDIUM): local=`(missing)` vs remote=`4` — missing locally
- **pages** (MEDIUM): local=`(missing)` vs remote=`728` — missing locally
- **publisher** (MEDIUM): local=`Prentice-Hall` vs remote=`Elsevier BV` — mismatch

## Keeler2011

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Kelm2007

- Source of remote metadata: `crossref:doi`
- **isbn_format** (LOW): local=`0740-3194 (Print)\r0740-3194 (Linking)` vs remote=`(none found)` — isbn contains hyphens/spaces but isn't a single clean ISBN/ISSN once stripped (multiple values, '(Print)'/'(Electronic)'/'(Linking)' annotations, or similar) -- review manually rather than risk mangling it

## Kendall2017

- Source of remote metadata: `crossref:doi`
- **venue_name** (LOW): local=`Advances in Neural Information Processing Systems` vs remote=`(none found)` — recognized venue (NEURIPS) but no ordinal number ('34th') found in the booktitle to build the canonical 'Proceedings of the Nth ...' form -- look up the correct ordinal and fill in manually
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Keskar2017

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Khan2019

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Khan2022

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Kim

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Kim2017

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Kim2024

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Kingma2015

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Kish1965

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Klambauer2017

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Koehl1999

- Source of remote metadata: `crossref:doi`
- **number_format** (LOW): local=`3-4` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)

## Koenker1978

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Koenker, Roger and {{Basset Jr.}}, Gilbert` vs remote=`Roger Koenker and Gilbert Bassett` — author verdict=PARTIAL_MATCH -- author 2: local="Basset Jr., Gilbert" vs remote="Gilbert Bassett" (surname differs: "basset jr." vs "bassett")

## Kofler2023

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Kolmogorov1933

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Koneputugodage2025

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1109/cvpr52734.2025.01258` — DOI available but missing locally
- **journal** (MEDIUM): local=`Proceedings of the 42nd International Conference on Computer Vision and Pattern Recognition` vs remote=`Proceedings of the 2025 IEEE/CVF Conference on Computer Vision and Pattern Recognition` — mismatch
- **publisher** (MEDIUM): local=`OpenReview.net` vs remote=`IEEE` — mismatch

## Kong2021

- Source of remote metadata: `crossref:doi`
- **volume_format** (LOW): local=`2021-May` vs remote=`(none found)` — volume is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)
- **number_format** (LOW): local=`Icra` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)

## Kouw2018

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Krahenbul2011

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Kreis2020

- Source of remote metadata: `crossref:doi`
- **number_format** (LOW): local=`May 2020` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)

## Kreitner2021

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Kristiadi2020

- Source of remote metadata: `none`
- **volume_format** (LOW): local=`PartF16814` vs remote=`(none found)` — volume is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Krizhevsky2012

- Source of remote metadata: `crossref:query`
- **venue_name** (LOW): local=`Advances in Neural Information Processing Systems` vs remote=`(none found)` — recognized venue (NEURIPS) but no ordinal number ('34th') found in the booktitle to build the canonical 'Proceedings of the Nth ...' form -- look up the correct ordinal and fill in manually
- **address** (LOW): local=`(missing)` vs remote=`(none found)` — conference city missing -- add the city (or 'Virtual' if held remotely) via apply_decision.py
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1145/3065386` — DOI available but missing locally
- **year** (MEDIUM): local=`2012` vs remote=`2017` — mismatch
- **journal** (MEDIUM): local=`Advances in Neural Information Processing Systems` vs remote=`Proceedings of the Communications of the ACM` — mismatch
- **volume** (MEDIUM): local=`25` vs remote=`60` — mismatch
- **number** (MEDIUM): local=`(missing)` vs remote=`6` — missing locally
- **pages** (MEDIUM): local=`(missing)` vs remote=`84-90` — missing locally
- **publisher** (MEDIUM): local=`Curran Associates, Inc.` vs remote=`ACM` — mismatch

## Krizhevsky2017

- Source of remote metadata: `crossref:doi`
- **address** (LOW): local=`(missing)` vs remote=`(none found)` — conference city missing -- add the city (or 'Virtual' if held remotely) via apply_decision.py

## Kuleshov2018

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Kumamaru2010

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Kwon2021

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Kyathanahally2018

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Kyathanahally, Sreenath P and D{\:o}ring, Andr{\'e} and Kreis, Roland` vs remote=`Sreenath P. Kyathanahally and André Döring and Roland Kreis` — author verdict=PARTIAL_MATCH -- author 2: local="D\:oring, André" vs remote="André Döring" (surname differs: "d\:oring" vs "döring")

## Kyathanahally2018a

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Kyathanahally, Sreenath P and Mocioiu, Victor and Barros, Nuno Pedrosa De and Slotboom, Johannes and Wright, Alan J and Juli, Margarida and Ar, Carles` vs remote=`Sreenath P. Kyathanahally and Victor Mocioiu and Nuno Pedrosa de Barros and Johannes Slotboom and Alan J. Wright and Margarida Julià‐Sapé and Carles Arús and Roland Kreis` — author verdict=PARTIAL_MATCH -- 7 local author(s) vs 8 remote -- different count

## LaMaster2022

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## LaMaster2024

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## LaMaster2025a

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## LaMaster2026

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## LaMaster2026a

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Lai2017

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Lai, Wei-sheng and Ahuja, Narendra and Yang, Ming-hsuan and Tech, Virginia` vs remote=`Wei-Sheng Lai and Jia-Bin Huang and Narendra Ahuja and Ming-Hsuan Yang` — author verdict=PARTIAL_MATCH -- author 2: local="Ahuja, Narendra" vs remote="Jia-Bin Huang" (surname differs: "ahuja" vs "huang"); author 3: local="Yang, Ming-hsuan" vs remote="Narendra Ahuja" (surname differs: "yang" vs "ahuja"); author 4: local="Tech, Virginia" vs remote="Ming-Hsuan Yang" (surname differs: "tech" vs "yang")

## Lakshminarayanan2017

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Lam2020

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Landheer2019b

- Source of remote metadata: `crossref:doi`
- **title** (MEDIUM): local=`Erratum to: Dephasing optimization through coherence order pathway selection (DOTCOPS) for improved crusher schemes in MR spectroscopy` vs remote=`Erratum to: Dephasing optimization through coherence order pathway selection (DOTCOPS) for improved crusher schemes in MR spectroscopy (Magn Reson Med. 2019;81:2209‐2222)` — titles differ beyond formatting

## Landheer2020

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1002/nbm.4324` — DOI available but missing locally
- **author** (MEDIUM): local=`Landheer, Karl and Gajdo{\v{s}}{\'\i}k, Martin and Juchem, Christoph` vs remote=`Karl Landheer and Martin Gajdošík and Christoph Juchem` — author verdict=PARTIAL_MATCH -- author 2: local="Gajdoš\'\ik, Martin" vs remote="Martin Gajdošík" (surname differs: "gajdoš\'\ik" vs "gajdošík")
- **publisher** (MEDIUM): local=`Wiley Online Library` vs remote=`Wiley` — mismatch

## Langs2015

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Langs, Georg` vs remote=`Marie Bieth and Rene Donner and Georg Langs and Markus Schwaiger and Bjoern Menze` — author verdict=PARTIAL_MATCH -- 1 local author(s) vs 5 remote -- different count

## Lanz2021

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Lanz, Bernard and Abaei, Alireza and Braissant, Olivier and Choi, In Young and Cudalbu, Cristina and Henry, Pierre Gilles and Gruetter, Rolf and Kara, Firat and Kantarci, Kejal and Lee, Phil and Lutz, Norbert W. and Marja{\'{n}}ska, Ma{\l}gorzata and Mlyn{\'{a}}rik, Vladim{\'{i}}r and Rasche, Volker and Xin, Lijing and Valette, Julien and Behar, Kevin and Boumezbeur, Fawzi and Deelchand, Dinesh Kumar and Dreher, Wolfgang and Klaunberg, Brenda A. and Ligneul, Clemence and Lindquist, Diana M. and {\"{O}}z, G{\"{u}}lin and Tk{\'{a}}{\v{c}}, Ivan and Williams, Steve R.` vs remote=`Bernard Lanz and Alireza Abaei and Olivier Braissant and In‐Young Choi and Cristina Cudalbu and Pierre‐Gilles Henry and Rolf Gruetter and Firat Kara and Kejal Kantarci and Phil Lee and Norbert W. Lutz and Małgorzata Marjańska and Vladimír Mlynárik and Volker Rasche and Lijing Xin and Julien Valette` — author verdict=PARTIAL_MATCH -- 26 local author(s) vs 16 remote -- different count

## Laplace1812

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Larsen2021

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Larsen, Ryan J and Gagoski, Borjan and Litt, Jonathan and Morton, Sarah U and Grant, P Ellen and Sutton, Bradley P` vs remote=`Ryan J. Larsen and Borjan Gagoski and Sarah U. Morton and Yangming Ou and Rutvi Vyas and Jonathan Litt and P. Ellen Grant and Bradley P. Sutton` — author verdict=PARTIAL_MATCH -- 6 local author(s) vs 8 remote -- different count

## Larson2021

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Larsson2016

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Latinne2001

- Source of remote metadata: `none`
- **address** (LOW): local=`(missing)` vs remote=`(none found)` — conference city missing -- add the city (or 'Virtual' if held remotely) via apply_decision.py
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Law2003

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Lazaro-Gredilla2010

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`{L\'{a}zaro-Gredilla}, Miguel and {Figueiras-Vidal}, An\'{i}bal R.` vs remote=`M Lazaro-Gredilla and A R Figueiras-Vidal` — author verdict=PARTIAL_MATCH -- author 1: local="Lázaro-Gredilla, Miguel" vs remote="M Lazaro-Gredilla" (surname differs: "lázaro-gredilla" vs "lazaro-gredilla")

## Ledig2017

- Source of remote metadata: `crossref:doi`
- **issn_format** (LOW): local=`1063-6919/17` vs remote=`(none found)` — issn contains hyphens/spaces but isn't a single clean ISBN/ISSN once stripped (multiple values, '(Print)'/'(Electronic)'/'(Linking)' annotations, or similar) -- review manually rather than risk mangling it
- **author** (MEDIUM): local=`Ledig, Christian and Theis, Lucas and Husz{\'{a}}r, Ferenc and Caballero, Jose and Cunningham, Andrew and Acosta, Alejandro and Aitken, Andrew and Tejani, Alykhan and Totz, Johannes and Wang, Zehan and Shi, Wenzhe` vs remote=`Christian Ledig and Lucas Theis and Ferenc Huszar and Jose Caballero and Andrew Cunningham and Alejandro Acosta and Andrew Aitken and Alykhan Tejani and Johannes Totz and Zehan Wang and Wenzhe Shi` — author verdict=PARTIAL_MATCH -- author 3: local="Huszár, Ferenc" vs remote="Ferenc Huszar" (surname differs: "huszár" vs "huszar")

## Lee2013

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Lee2018

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Lee, Dongwook and Yoo, Jaejun and Tak, Sungho` vs remote=`Dongwook Lee and Jaejun Yoo and Sungho Tak and Jong Chul Ye` — author verdict=PARTIAL_MATCH -- 3 local author(s) vs 4 remote -- different count

## Lekadir2025

- Source of remote metadata: `crossref:doi`
- **title** (MEDIUM): local=`FUTURE-AI: International Consensus Guideline for Trustworthy and Deployable Artificial Intelligence in Healthcare Trustworthy AI Tools in Healthcare` vs remote=`FUTURE-AI: international consensus guideline for trustworthy and deployable artificial intelligence in healthcare` — titles differ beyond formatting
- **author** (MEDIUM): local=`Lekadir, Karim and Frangi, Alejandro F and Porras, Antonio R and Glocker, Ben and Cintas, Celia and Langlotz, Curtis P and Weicken, Eva and Asselbergs, Folkert W and Prior, Fred and Collins, Gary S and Kaissis, Georgios and Tsakou, Gianna and Buvat, Ir{\`e}ne and Kalpathy-Cramer, Jayashree and Mongan, John and Schnabel, Julia A and Kushibar, Kaisar and Riklund, Katrine and Marias, Kostas and Amugongo, Lameck M and Fromont, Lauren A and Maier-Hein, Lena and Cerd{\'a}-Alberich, Leonor and Mart{\'i}-Bonmat{\'i}, Luis and Cardoso, M Jorge and Bobowicz, Maciej and Shabani, Mahsa and Tsiknakis, Manolis and Zuluaga, Maria A and Fritzsche, Marie-christine and Camacho, Marina and Linguraru, Marius George and Wenzel, Markus and Bruijne, Marleen De and Tolsgaard, Martin G and Goisauf, Melanie and Abad{\'i}a, M{\'o}nica Cano and Papanikolaou, Nikolaos and Lazrak, Noussair and Pujol, Oriol and Osuala, Richard and Napel, Sandy and Colantonio, Sara and Joshi, Smriti and Klein, Stefan and Auss{\'o}, Susanna and Rogers, Wendy A and Salahuddin, Zohaib and Starmans, Martijn P A` vs remote=`Karim Lekadir and Alejandro F Frangi and Antonio R Porras and Ben Glocker and Celia Cintas and Curtis P Langlotz and Eva Weicken and Folkert W Asselbergs and Fred Prior and Gary S Collins and Georgios Kaissis and Gianna Tsakou and Irène Buvat and Jayashree Kalpathy-Cramer and John Mongan and Julia A Schnabel and Kaisar Kushibar and Katrine Riklund and Kostas Marias and Lameck M Amugongo and Lauren A Fromont and Lena Maier-Hein and Leonor Cerdá-Alberich and Luis Martí-Bonmatí and M Jorge Cardoso and Maciej Bobowicz and Mahsa Shabani and Manolis Tsiknakis and Maria A Zuluaga and Marie-Christine Fritzsche and Marina Camacho and Marius George Linguraru and Markus Wenzel and Marleen De Bruijne and Martin G Tolsgaard and Melanie Goisauf and Mónica Cano Abadía and Nikolaos Papanikolaou and Noussair Lazrak and Oriol Pujol and Richard Osuala and Sandy Napel and Sara Colantonio and Smriti Joshi and Stefan Klein and Susanna Aussó and Wendy A Rogers and Zohaib Salahuddin and Martijn P A Starmans` — author verdict=PARTIAL_MATCH -- author 34: local="Bruijne, Marleen De" vs remote="Marleen De Bruijne" (surname differs: "bruijne" vs "de bruijne")

## Levene1960

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Levitt2003

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Levy1937

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Li2017

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Li2018

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Li2018b

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Li2018c

- Source of remote metadata: `crossref:doi`
- **address** (LOW): local=`(missing)` vs remote=`(none found)` — conference city missing -- add the city (or 'Virtual' if held remotely) via apply_decision.py

## Li2020

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Li, Xianqi and Strasser, Bernhard and Jafari-khouzani, Kourosh and Thapa, Bijaya and Small, Julia and Cahil, Daniel P and Dietrich, Jorg and Batchelor, Tracy T and Andronesi, Ovidiu C` vs remote=`Xianqi Li and Bernhard Strasser and Kourosh Jafari-Khouzani and Bijaya Thapa and Julia Small and Daniel P. Cahill and Jorg Dietrich and Tracy T. Batchelor and Ovidiu C. Andronesi` — author verdict=PARTIAL_MATCH -- author 6: local="Cahil, Daniel P" vs remote="Daniel P. Cahill" (surname differs: "cahil" vs "cahill")

## Li2022

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Li, Ziqiang and Usman, Muhammad and Tao, Rentuo and Xia, Pengfei and Wang, Chaoyue and Chen, Huanhuan and Li, Bin` vs remote=`Ziqiang Li and Muhammad Usman and Rentuo Tao and Pengfei Xia and Chaoyue Wang and Huanhuan Chen and Bin Li` — author verdict=PARTIAL_MATCH -- author 7: local="Li, Bin" vs remote="Bin Li" (surname differs: "li" vs "bin li")

## Li2024

- Source of remote metadata: `crossref:doi`
- **address** (LOW): local=`(missing)` vs remote=`(none found)` — conference city missing -- add the city (or 'Virtual' if held remotely) via apply_decision.py

## Liaw2018

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Lin1989

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.2307/2532051` — DOI available but missing locally
- **journal** (MEDIUM): local=`Biomatrics` vs remote=`Biometrics` — mismatch
- **pages** (MEDIUM): local=`255--268` vs remote=`255` — mismatch
- **publisher** (MEDIUM): local=`(missing)` vs remote=`JSTOR` — missing locally

## Lin2013

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Lin2017

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Lin, Tsung-Yi and Goyal, Priya and Girshick, Ross and He, Kaiming and Doll\'{a}r, Piotr` vs remote=`Tsung-Yi Lin and Priya Goyal and Ross Girshick and Kaiming He and Piotr Dollar` — author verdict=PARTIAL_MATCH -- author 5: local="Dollár, Piotr" vs remote="Piotr Dollar" (surname differs: "dollár" vs "dollar")

## Lin2020a

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Lipkova2018

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Lipkova2018a

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Lipton2018

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Liu2016

- Source of remote metadata: `crossref:doi`
- **title** (MEDIUM): local=`Improved low-rank filtering of magnetic resonance spectroscopic imaging data corrupted by noise and B0 field inhomogeneity` vs remote=`Improved Low-Rank Filtering of Magnetic Resonance Spectroscopic Imaging Data Corrupted by Noise and &lt;i>B&lt;/i>&lt;sub>0&lt;/sub> Field Inhomogeneity` — titles differ beyond formatting

## Liu2016a

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Liu2021

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Liu2021a

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Liu2023

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1101/2023.08.31.23294888` — DOI available but missing locally
- **publisher** (MEDIUM): local=`(missing)` vs remote=`openRxiv` — missing locally

## Liu2025

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Long2018

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Long2024

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Long, Yu and Yi, Huang and Lin, Ru and Yueh, Shang` vs remote=`Yu-Long Huang and Yi-Ru Lin and Shang-Yueh Tsai` — author verdict=PARTIAL_MATCH -- 4 local author(s) vs 3 remote -- different count

## Loshchilov2017

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Loshchilov2019

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Louis2016

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Louis, David N and Perry, Arie and Reifenberger, {\textperiodcentered} Guido and {Von Deimling}, Andreas and Figarella-Branger, Dominique and Webster, {\textperiodcentered} and Cavenee, K and Ohgaki, Hiroko and O\texttrademark{}ar, {\textperiodcentered} and Wiestler, D and Kleihues, Paul and David, {\textperiodcentered} and Ellison, W` vs remote=`David N. Louis and Arie Perry and Guido Reifenberger and Andreas von Deimling and Dominique Figarella-Branger and Webster K. Cavenee and Hiroko Ohgaki and Otmar D. Wiestler and Paul Kleihues and David W. Ellison` — author verdict=PARTIAL_MATCH -- 13 local author(s) vs 10 remote -- different count

## Lu2019

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Lu, Jie and Liu, Anjin and Dong, Fan and Gu, Feng` vs remote=`Jie Lu and Anjin Liu and Fan Dong and Feng Gu and Joao Gama and Guangquan Zhang` — author verdict=PARTIAL_MATCH -- 4 local author(s) vs 6 remote -- different count

## Lukas2004

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Ma2022

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Ma, David J and Lee, Hortense A-M. and Yuming, Le and Laine, Andrew F. and Lieberman, Jeffery A and Rothman, Douglas L and Small, Scott A and Guo, Jia` vs remote=`David J. Ma and Hortense A‐M. Le and Yuming Ye and Andrew F. Laine and Jeffery A. Lieberman and Douglas L. Rothman and Scott A. Small and Jia Guo` — author verdict=PARTIAL_MATCH -- author 2: local="Lee, Hortense A-M." vs remote="Hortense A‐M. Le" (surname differs: "lee" vs "le"); author 3: local="Yuming, Le" vs remote="Yuming Ye" (surname differs: "yuming" vs "ye")

## Ma2025

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Maas2013

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Mackay2003

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1109/tit.2004.834752` — DOI available but missing locally
- **year** (MEDIUM): local=`2003` vs remote=`2004` — mismatch
- **journal** (MEDIUM): local=`(missing)` vs remote=`IEEE Transactions on Information Theory` — missing locally
- **volume** (MEDIUM): local=`(missing)` vs remote=`50` — missing locally
- **number** (MEDIUM): local=`(missing)` vs remote=`10` — missing locally
- **pages** (MEDIUM): local=`(missing)` vs remote=`2544-2545` — missing locally
- **publisher** (MEDIUM): local=`Cambridge University Press` vs remote=`IEEE` — mismatch

## Maddison2017

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Manufacturers2016

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Marchese2008

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Marjanska2022

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`{Marja{\'{n}}ska, Ma{\l}gorzata} and {Deelchand, Dinesh K.} and {Kreis, Roland} and {The 2016 ISMRM MRS Study Group Fitting Challenge Team}` vs remote=`Małgorzata Marjańska and Dinesh K. Deelchand and Roland Kreis` — author verdict=PARTIAL_MATCH -- 4 local author(s) vs 3 remote -- different count

## Massey1951

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Maudsley2020

- Source of remote metadata: `crossref:doi`
- **number_format** (LOW): local=`February` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)

## Mazumder2023

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## McBride2005

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## McKiernan2023

- Source of remote metadata: `crossref:doi`
- **number_format** (LOW): local=`January` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)

## Mehrabi2019

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Meignan2022

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Meignan, Michel and Boellaard, Ronald` vs remote=`Fanny Orlhac and Jakoba J. Eertink and Anne-Ségolène Cottereau and Josée M. Zijlstra and Catherine Thieblemont and Michel Meignan and Ronald Boellaard and Irène Buvat` — author verdict=PARTIAL_MATCH -- 2 local author(s) vs 8 remote -- different count

## Menze2011

- Source of remote metadata: `crossref:doi`
- **title** (LOW): local=`Multimodale Analyse medizinischer Bilder: Von der Darstellung zur Krankheits-Modellierung` vs remote=`Multimodal medical image analysis: From visualization to disease modeling` — titles substantially different -- possible wrong match

## Menze2011a

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Menze2011b

- Source of remote metadata: `crossref:doi`
- **volume_format** (LOW): local=`6801 LNCS` vs remote=`(none found)` — volume is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)

## Menze2015

- Source of remote metadata: `crossref:doi`
- **isbn_format** (LOW): local=`1558-254X (Electronic); 0278-0062 (Linking)` vs remote=`(none found)` — isbn contains hyphens/spaces but isn't a single clean ISBN/ISSN once stripped (multiple values, '(Print)'/'(Electronic)'/'(Linking)' annotations, or similar) -- review manually rather than risk mangling it
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Merkofer2025

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1002/nbm.70038` — DOI available but missing locally
- **publisher** (MEDIUM): local=`(missing)` vs remote=`Wiley` — missing locally

## Merkofer2025a

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Meronen2020

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Meronen2021

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Meyerspeer2020

- Source of remote metadata: `crossref:doi`
- **number_format** (LOW): local=`December 2019` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)
- **author** (MEDIUM): local=`Meyerspeer, Martin and Boesch, Chris and Cameron, Donnie and Dezortov{\'{a}}, Monika and Forbes, Sean C. and Heerschap, Arend and Jeneson, Jeroen A.L. and Kan, Hermien E. and Kent, Jane and Layec, Gwena{\"{e}}l and Prompers, Jeanine J. and Reyngoudt, Harmen and Sleigh, Alison and Valkovi{\v{c}}, Ladislav and Kemp, Graham J. and Baligand, C{\'{e}}line and Carlier, Pierre G. and Chatel, Benjamin and Damon, Bruce and Heskamp, Linda and H{\'{a}}jek, Milan and Jooijmans, Melissa and Krssak, Martin and Reichenbach, Juergen and Schmid, Albrecht and Slade, Jill and Vandenborne, Krista and Walter, Glenn A. and Willis, David` vs remote=`Martin Meyerspeer and Chris Boesch and Donnie Cameron and Monika Dezortová and Sean C. Forbes and Arend Heerschap and Jeroen A.L. Jeneson and Hermien E. Kan and Jane Kent and Gwenaël Layec and Jeanine J. Prompers and Harmen Reyngoudt and Alison Sleigh and Ladislav Valkovič and Graham J. Kemp` — author verdict=PARTIAL_MATCH -- 29 local author(s) vs 15 remote -- different count

## Micikevicius2018

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Mikolov2013

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.3126/jiee.v3i1.34327` — DOI available but missing locally
- **title** (MEDIUM): local=`Efficient Estimation of Word Representations in Vector Space` vs remote=`Efficient Estimation of Nepali Word Representations in Vector Space` — titles differ beyond formatting
- **author** (LOW): local=`Mikolov, Tom{\'a}s and Chen, Kai and Corrado, Greg and Dean, Jeffrey` vs remote=`Janardan Bhatta and Dipesh Shrestha and Santosh Nepal and Saurav Pandey and Shekhar Koirala` — author verdict=MISMATCH -- 4 local author(s) vs 5 remote -- different count
- **year** (MEDIUM): local=`2013` vs remote=`2020` — mismatch
- **journal** (MEDIUM): local=`Proceedings of the 1st International Conference on Learning Representations` vs remote=`Proceedings of the Journal of Innovations in Engineering Education` — mismatch
- **volume** (MEDIUM): local=`(missing)` vs remote=`3` — missing locally
- **number** (MEDIUM): local=`(missing)` vs remote=`1` — missing locally
- **pages** (MEDIUM): local=`1--12` vs remote=`71-77` — mismatch
- **publisher** (MEDIUM): local=`OpenReview.net` vs remote=`JOL` — mismatch

## MilaniFard2016

- Source of remote metadata: `none`
- **number_format** (LOW): local=`I` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Mirza2014

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Mitchell1997

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Miyato2018

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Mobadersany2018

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Mobadersany, Pooya and Yousefi, Safoora and Amgad, Mohamed and Gu\texttrademark{}an, David A and Barnholtz-Sloan, Jill S and {Vel{\'{a}}zquez Vega}, Jos{\'{e}} E. and Brat, Daniel J. and Cooper, Lee A. D.` vs remote=`Pooya Mobadersany and Safoora Yousefi and Mohamed Amgad and David A. Gutman and Jill S. Barnholtz-Sloan and José E. Velázquez Vega and Daniel J. Brat and Lee A. D. Cooper` — author verdict=PARTIAL_MATCH -- author 4: local="Gu\texttrademarkan, David A" vs remote="David A. Gutman" (surname differs: "gu\texttrademarkan" vs "gutman"); author 6: local="Velázquez Vega, José E." vs remote="José E. Velázquez Vega" (surname differs: "velázquez vega" vs "vega")

## Montavon2012

- Source of remote metadata: `crossref:doi`
- **title** (LOW): local=`Neural Networks: Tricks of the Trade Second Edition` vs remote=`Neural Networks: Tricks of the Trade` — titles substantially different -- possible wrong match

## Mooney1993

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.2307/2290969` — DOI available but missing locally
- **author** (MEDIUM): local=`Mooney, Christopher Z and Duval, Robert D and Duvall, Robert` vs remote=`AA and Christopher Z. Mooney and Robert D. Duval` — author verdict=PARTIAL_MATCH -- author 1: local="Mooney, Christopher Z" vs remote="AA" (surname differs: "mooney" vs "aa"); author 2: local="Duval, Robert D" vs remote="Christopher Z. Mooney" (surname differs: "duval" vs "mooney"); author 3: local="Duvall, Robert" vs remote="Robert D. Duval" (surname differs: "duvall" vs "duval")
- **year** (MEDIUM): local=`1993` vs remote=`1994` — mismatch
- **journal** (MEDIUM): local=`(missing)` vs remote=`Journal of the American Statistical Association` — missing locally
- **volume** (MEDIUM): local=`(missing)` vs remote=`89` — missing locally
- **number** (MEDIUM): local=`95` vs remote=`427` — mismatch
- **pages** (MEDIUM): local=`(missing)` vs remote=`1150` — missing locally
- **publisher** (MEDIUM): local=`sage` vs remote=`JSTOR` — mismatch

## Moratal2008

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Moratal, D` vs remote=`D Moratal and A Valles-Luch and L Marti-Bonmati and ME Brummer` — author verdict=PARTIAL_MATCH -- 1 local author(s) vs 4 remote -- different count

## Moritz2018

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Mosconi2014

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Mosconi, E. and Sima, D. M. and {Osorio Garcia}, M. I. and Fontanella, M. and Fiorini, S. and {Van Huffel}, S. and Marzola, P.` vs remote=`E. Mosconi and D. M. Sima and M. I. Osorio Garcia and M. Fontanella and S. Fiorini and S. Van Huffel and P. Marzola` — author verdict=PARTIAL_MATCH -- author 3: local="Osorio Garcia, M. I." vs remote="M. I. Osorio Garcia" (surname differs: "osorio garcia" vs "garcia")

## Mosso2022

- Source of remote metadata: `crossref:doi`
- **number_format** (LOW): local=`may` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)

## Mugler1991

- Source of remote metadata: `crossref:doi`
- **title** (MEDIUM): local=`Rapid 3-Dimensional T1-Weighted Mr Imaging with the MP-Rage Sequence` vs remote=`Rapid three‐dimensional T1‐weighted MR imaging with the MP‐RAGE sequence` — titles differ beyond formatting

## Muhlenstadt2024

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Muller2019

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Muthupillai1995

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## N/A

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## N/Aa

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Nagaraja2019

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Nagaraja, Bharath Halandur and Debals, Otto and Sima, Diana M and Himmelreich, Uwe and Lathauwer, Lieven De and Huffel, Sabine Van` vs remote=`Bharath Halandur Nagaraja and Otto Debals and Diana M. Sima and Uwe Himmelreich and Lieven De Lathauwer and Sabine Van Huffel` — author verdict=PARTIAL_MATCH -- author 5: local="Lathauwer, Lieven De" vs remote="Lieven De Lathauwer" (surname differs: "lathauwer" vs "de lathauwer"); author 6: local="Huffel, Sabine Van" vs remote="Sabine Van Huffel" (surname differs: "huffel" vs "van huffel")

## Nair2010

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Naseer2021

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Nayak2024

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Near2015

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1002/mrm.25094` — DOI available but missing locally
- **journal** (MEDIUM): local=`Magnetic resonance in medicine` vs remote=`Magnetic Resonance in Medicine` — mismatch
- **publisher** (MEDIUM): local=`Wiley Online Library` vs remote=`Wiley` — mismatch

## Nelson2003

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Nesterov1983

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Nguyen2017

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Nguyen2018

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Nguyen2025

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Nixon2019

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Noll2006

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Normal1998

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1001/jama.2009.1734` — DOI available but missing locally
- **author** (LOW): local=`Normal, Geoffrey R and Streiner, David L` vs remote=`Naomi Vaisrub` — author verdict=MISMATCH -- 2 local author(s) vs 1 remote -- different count
- **year** (MEDIUM): local=`1998` vs remote=`2009` — mismatch
- **journal** (MEDIUM): local=`(missing)` vs remote=`JAMA` — missing locally
- **volume** (MEDIUM): local=`(missing)` vs remote=`302` — missing locally
- **number** (MEDIUM): local=`(missing)` vs remote=`20` — missing locally
- **pages** (MEDIUM): local=`(missing)` vs remote=`2260` — missing locally
- **publisher** (MEDIUM): local=`B.C. Decker Inc.` vs remote=`AMA` — mismatch

## Ogg1994

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Ogg, Richard J. and Kingsley, Peter B. and Taylor, J. Steven` vs remote=`R.J. Ogg and R.B. Kingsley and J.S. Taylor` — author verdict=LIKELY_MATCH -- author 2: local="Kingsley, Peter B." vs remote="R.B. Kingsley" (given-name initials differ: pb vs rb)

## Oktay2018

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Olliverre2018

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Olliverre, Nathan and Yang, Guang and Slabaugh, Gregory and {Carlos Reyes-Aldasoro}, Constantino and Alonso, Eduardo` vs remote=`Nathan Olliverre and Guang Yang and Gregory Slabaugh and Constantino Carlos Reyes-Aldasoro and Eduardo Alonso` — author verdict=PARTIAL_MATCH -- author 4: local="Carlos Reyes-Aldasoro, Constantino" vs remote="Constantino Carlos Reyes-Aldasoro" (surname differs: "carlos reyes-aldasoro" vs "reyes-aldasoro")

## Oz2014

- Source of remote metadata: `crossref:doi`
- **title** (MEDIUM): local=`Clinical Proton MR Spectroscopy in Central Nervous System` vs remote=`Clinical Proton MR Spectroscopy in Central Nervous System Disorders` — titles differ beyond formatting
- **author** (MEDIUM): local=`{\"O}z, G{\"u}lin and Alger, Jeffry R. and Barker, Peter B. and Bartha, Robert and Bizzi, Alberto and Boesch, Chris and Bolan, Patrick J. and Brindle, Kevin M. and Cudalbu, Cristina and Din{\c{c}}er, Alp and Dydak, Ulrike and Emir, Uzay E. and Frahm, Jens and Gonz{\'a}lez, Ram{\'o}n Gilberto and Gruber, Stephan and Gruetter, Rolf and Gupta, Rakesh K. and Heerschap, Arend and Henning, Anke and Hetherington, Hoby P. and Howe, Franklyn A. and H{\"u}ppi, Petra S. and Hurd, Ralph E. and Kantarci, Kejal and Klomp, Dennis W. J. and Kreis, Roland and Kruiskamp, Marijn J. and Leach, Martin O. and Lin, Alexander P. and Luijten, Peter R. and gorzata Marja{\'n}ska, Ma\l and Maudsley, Andrew A. and Meyerhoff, Dieter J. and Mountford, Carolyn E. and Nelson, Sarah J. and Pamir, M. Necmettin and Pan, Jullie W. and Peet, Andrew C. and Poptani, Harish and Posse, Stefan and Pouwels, Petra J. W. and Ratai, Eva-Maria and Ross, Brian D. and Scheenen, Tom W. J. and Schuster, Christian and Smith, Ian C. P. and Soher, Brian J. and Tk{\'a}\v{c}, Ivan and Vigneron, Daniel B. and Kauppinen, Risto A.` vs remote=`Gülin Öz and Jeffry R. Alger and Peter B. Barker and Robert Bartha and Alberto Bizzi and Chris Boesch and Patrick J. Bolan and Kevin M. Brindle and Cristina Cudalbu and Alp Dinçer and Ulrike Dydak and Uzay E. Emir and Jens Frahm and Ramón Gilberto González and Stephan Gruber and Rolf Gruetter and Rakesh K. Gupta and Arend Heerschap and Anke Henning and Hoby P. Hetherington and Franklyn A. Howe and Petra S. Hüppi and Ralph E. Hurd and Kejal Kantarci and Dennis W. J. Klomp and Roland Kreis and Marijn J. Kruiskamp and Martin O. Leach and Alexander P. Lin and Peter R. Luijten and Małgorzata Marjańska and Andrew A. Maudsley and Dieter J. Meyerhoff and Carolyn E. Mountford and Sarah J. Nelson and M. Necmettin Pamir and Jullie W. Pan and Andrew C. Peet and Harish Poptani and Stefan Posse and Petra J. W. Pouwels and Eva-Maria Ratai and Brian D. Ross and Tom W. J. Scheenen and Christian Schuster and Ian C. P. Smith and Brian J. Soher and Ivan Tkáč and Daniel B. Vigneron and Risto A. Kauppinen` — author verdict=PARTIAL_MATCH -- author 31: local="gorzata Marjańska, Ma\l" vs remote="Małgorzata Marjańska" (surname differs: "gorzata marjańska" vs "marjańska")

## Oz2020

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`{\"{O}}z, G{\"{u}}lin and Deelchand, Dinesh K. and Wijnen, Jannie P. and Mlyn{\'{a}}rik, Vladim{\'{i}}r and Xin, Lijing and Mekle, Ralf and Noeske, Ralph and Scheenen, Tom W.J. and Tk{\'{a}}{\v{c}}, Ivan and Andronesi, Ovidiu and Barker, Peter B. and Bartha, Robert and Berrington, Adam and Boer, Vincent and Cudalbu, Christina and Emir, Uzay E. and Ernst, Thomas and Fillmer, Ariane and Heerschap, Arend and Henry, Pierre Gilles and Hurd, Ralph E. and Joers, James M. and Juchem, Christoph and Kan, Hermien E. and Klomp, Dennis W.J. and Kreis, Roland and Landheer, Karl and Mangia, Silvia and Marja{\'{n}}ska, Ma{\l}gorzata and Near, Jamie and Ratai, Eva M. and Ronen, Itamar and Slotboom, Johannes and Soher, Brian J. and Terpstra, Melissa and Valette, Julien and {Van der Graaf}, Marinette and Wilson, Martin` vs remote=`Gülin Öz and Dinesh K. Deelchand and Jannie P. Wijnen and Vladimír Mlynárik and Lijing Xin and Ralf Mekle and Ralph Noeske and Tom W.J. Scheenen and Ivan Tkáč` — author verdict=PARTIAL_MATCH

## Oz2021

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`{\"{O}}z, G{\"{u}}lin and Deelchand, Dinesh K. and Wijnen, Jannie P. and Mlyn{\'{a}}rik, Vladim{\'{i}}r and Xin, Lijing and Mekle, Ralf and Noeske, Ralph and Scheenen, Tom W.J. and Tk{\'{a}}{\v{c}}, Ivan and Andronesi, Ovidiu and Barker, Peter B. and Bartha, Robert and Berrington, Adam and Boer, Vincent and Cudalbu, Christina and Emir, Uzay E. and Ernst, Thomas and Fillmer, Ariane and Heerschap, Arend and Henry, Pierre Gilles and Hurd, Ralph E. and Joers, James M. and Juchem, Christoph and Kan, Hermien E. and Klomp, Dennis W.J. and Kreis, Roland and Landheer, Karl and Mangia, Silvia and Marja{\'{n}}ska, Ma{\l}gorzata and Near, Jamie and Ratai, Eva M. and Ronen, Itamar and Slotboom, Johannes and Soher, Brian J. and Terpstra, Melissa and Valette, Julien and {Van der Graaf}, Marinette and Wilson, Martin` vs remote=`Gülin Öz and Dinesh K. Deelchand and Jannie P. Wijnen and Vladimír Mlynárik and Lijing Xin and Ralf Mekle and Ralph Noeske and Tom W.J. Scheenen and Ivan Tkáč` — author verdict=PARTIAL_MATCH -- 38 local author(s) vs 9 remote -- different count

## Panday2022

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Parker-Holder2020

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Parrenin2013

- Source of remote metadata: `crossref:doi`
- **title** (MEDIUM): local=`Synchronous change of a\texttrademark{}ospheric CO2 and Antarctic temperature during the last deglacial warming` vs remote=`Synchronous Change of Atmospheric CO 2 and Antarctic Temperature During the Last Deglacial Warming` — titles differ beyond formatting

## Pascanu2013

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Paszke2019

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Pauly1991

- Source of remote metadata: `crossref:doi`
- **title** (MEDIUM): local=`Parameter relations for the {Shinnar}--{Le Roux} selective excitation pulse design algorithm` vs remote=`Parameter relations for the Shinnar-Le Roux selective excitation pulse design algorithm (NMR imaging)` — titles differ beyond formatting

## Pearson1895

- Source of remote metadata: `crossref:doi`
- **number_format** (LOW): local=`347-352` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)
- **title** (MEDIUM): local=`Note on regression and inheritance in the case of two parents` vs remote=`VII. Note on regression and inheritance in the case of two parents` — titles differ beyond formatting

## Pineda2022

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.52202/068431-0275` — DOI available but missing locally
- **journal** (MEDIUM): local=`Advances in Neural Information Processing Systems` vs remote=`Advances in Neural Information Processing Systems 35` — mismatch
- **pages** (MEDIUM): local=`(missing)` vs remote=`3801-3818` — missing locally
- **publisher** (MEDIUM): local=`(missing)` vs remote=`NEURIPS` — missing locally

## Pirenne2024

- Source of remote metadata: `crossref:doi`
- **number_format** (LOW): local=`April` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)

## Pirkl2020

- Source of remote metadata: `none`
- **address** (LOW): local=`(missing)` vs remote=`(none found)` — conference city missing -- add the city (or 'Virtual' if held remotely) via apply_decision.py
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Plewes2014

- Source of remote metadata: `none`
- **address** (LOW): local=`(missing)` vs remote=`(none found)` — conference city missing -- add the city (or 'Virtual' if held remotely) via apply_decision.py
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Posse2021

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Posse, Stefan and {Sa De La Rocque Guimaraes}, Bruno and Hutchins-Delgado, Troy and Vakamudi, Kishore and {Fotso Tagne}, Kevin and Moeller, Steen and Dager, Stephen R.` vs remote=`Stefan Posse and Bruno Sa De La Rocque Guimaraes and Troy Hutchins‐Delgado and Kishore Vakamudi and Kevin Fotso Tagne and Steen Moeller and Stephen R. Dager` — author verdict=PARTIAL_MATCH -- author 2: local="Sa De La Rocque Guimaraes, Bruno" vs remote="Bruno Sa De La Rocque Guimaraes" (surname differs: "sa de la rocque guimaraes" vs "guimaraes"); author 5: local="Fotso Tagne, Kevin" vs remote="Kevin Fotso Tagne" (surname differs: "fotso tagne" vs "tagne")

## Povazan2020

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Pova{\v{z}}an, Michal and Mikkelsen, Mark and Berrington, Adam and Bhattacharyya, Pallab K. and Brix, Maiken K. and Buur, Pieter F. and Cecil, Kim M. and Chan, Kimberly L. and Chen, David Y.T. and Craven, Alexander R. and Cuypers, Koen and Dacko, Michael and Duncan, Niall W. and Dydak, Ulrike and Edmondson, David A. and Ende, Gabriele and Ersland, Lars and Forbes, Megan A. and Gao, Fei and Greenhouse, Ian and Harris, Ashley D. and He, Naying and Heba, Stefanie and Hoggard, Nigel and Hsu, Tun Wei and Jansen, Jacobus F.A. and Kangarlu, Alayar and Lange, Thomas and {Marc Lebel}, R. and Li, Yan and Lin, Chien Yuan E. and Liou, Jy Kang and Lirng, Jiing Feng and Liu, Feng and Long, Joanna R. and Ma, Ruoyun and Maes, Celine and Moreno-Ortega, Marta and Murray, Scott O. and Noah, Sean and Noeske, Ralph and Noseworthy, Michael D. and Oeltzschner, Georg and Porges, Eric C. and Prisciandaro, James J. and Puts, Nicolaas A.J. and Roberts, Timothy P.L. and Sack, Markus and Sailasuta, Napapon and Saleh, Muhammad G. and Schallmo, Michael Paul and Simard, Nicholas and Stoffers, Diederick and Swinnen, Stephan P. and Tegenthoff, Martin and Truong, Peter and Wang, Guangbin and Wilkinson, Iain D. and Wittsack, Hans J{\"{o}}rg and Woods, Adam J. and Xu, Hongmin and Yan, Fuhua and Zhang, Chencheng and Zipunnikov, Vadim and Z{\"{o}}llner, Helge J. and Edden, Richard A.E. and Barker, Peter B.` vs remote=`Michal Považan and Mark Mikkelsen and Adam Berrington and Pallab K. Bhattacharyya and Maiken K. Brix and Pieter F. Buur and Kim M. Cecil and Kimberly L. Chan and David Y.T. Chen and Alexander R. Craven and Koen Cuypers and Michael Dacko and Niall W. Duncan and Ulrike Dydak and David A. Edmondson and Gabriele Ende and Lars Ersland and Megan A. Forbes and Fei Gao and Ian Greenhouse and Ashley D. Harris and Naying He and Stefanie Heba and Nigel Hoggard and Tun-Wei Hsu and Jacobus F. A. Jansen and Alayar Kangarlu and Thomas Lange and R. Marc Lebel and Yan Li and Chien-Yuan E. Lin and Jy-Kang Liou and Jiing-Feng Lirng and Feng Liu and Joanna R. Long and Ruoyun Ma and Celine Maes and Marta Moreno-Ortega and Scott O. Murray and Sean Noah and Ralph Noeske and Michael D. Noseworthy and Georg Oeltzschner and Eric C. Porges and James J. Prisciandaro and Nicolaas A. J. Puts and Timothy P. L. Roberts and Markus Sack and Napapon Sailasuta and Muhammad G. Saleh and Michael-Paul Schallmo and Nicholas Simard and Diederick Stoffers and Stephan P. Swinnen and Martin Tegenthoff and Peter Truong and Guangbin Wang and Iain D. Wilkinson and Hans-Jörg Wittsack and Adam J. Woods and Hongmin Xu and Fuhua Yan and Chencheng Zhang and Vadim Zipunnikov and Helge J. Zöllner and Richard A.E. Edden and Peter B. Barker` — author verdict=PARTIAL_MATCH -- author 29: local="Marc Lebel, R." vs remote="R. Marc Lebel" (surname differs: "marc lebel" vs "lebel"); author 31: local="Lin, Chien Yuan E." vs remote="Chien-Yuan E. Lin" (given-name initials differ: cye vs ce)

## Prisciandaro2022

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1101/2022.09.29.510115` — DOI available but missing locally
- **publisher** (MEDIUM): local=`(missing)` vs remote=`openRxiv` — missing locally

## Qi2020

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Qi, Jun and Member, Student and Du, Jun and Siniscalchi, Sabato Marco and Member, Senior and Ma, Xiaoli and Lee, Chin-hui` vs remote=`Jun Qi and Jun Du and Sabato Marco Siniscalchi and Xiaoli Ma and Chin-Hui Lee` — author verdict=PARTIAL_MATCH -- 7 local author(s) vs 5 remote -- different count

## Qin2020

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Qin2023

- Source of remote metadata: `crossref:doi`
- **address** (LOW): local=`(missing)` vs remote=`(none found)` — conference city missing -- add the city (or 'Virtual' if held remotely) via apply_decision.py

## Quinonero-Candela2009

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.7551/mitpress/7921.003.0013` — DOI available but missing locally
- **author** (LOW): local=`Qui{\~{n}}onero-Candela, Joaquin and Sugiyama, Masashi and Schwaighofer, Anton and Lawrence, Neil D` vs remote=`Arthur Gretton and Alex Smola and Jiayuan Huang and Marcel Schmittfull and Karsten Borgwardt and Bernhard Schölkopf` — author verdict=MISMATCH -- 4 local author(s) vs 6 remote -- different count
- **year** (MEDIUM): local=`2009` vs remote=`2008` — mismatch
- **publisher** (MEDIUM): local=`MIT Press` vs remote=`The MIT Press` — mismatch

## Radford2016

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1109/aiar.2018.8769811` — DOI available but missing locally
- **title** (MEDIUM): local=`Unsupervised Representation Learning with Deep Convolutional Generative Adversarial Networks` vs remote=`RDCGAN: Unsupervised Representation Learning With Regularized Deep Convolutional Generative Adversarial Networks` — titles differ beyond formatting
- **author** (LOW): local=`Radford, Alec and Metz, Luke and Chintala, Soumith` vs remote=`Mehran Mehralian and Babak Karasfi` — author verdict=MISMATCH -- 3 local author(s) vs 2 remote -- different count
- **year** (MEDIUM): local=`2016` vs remote=`2018` — mismatch
- **journal** (MEDIUM): local=`Proceedings of the 4th International Conference on Learning Representations` vs remote=`Proceedings of the 2018 9th Conference on Artificial Intelligence and Robotics and 2nd Asia-Pacific International Symposium` — mismatch
- **pages** (MEDIUM): local=`1--16` vs remote=`31-38` — mismatch
- **publisher** (MEDIUM): local=`arXiv` vs remote=`IEEE` — mismatch

## Rajpurkar2017

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Ramachandran2018

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Raudenbush2002

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1080/00401706.1994.10485413` — DOI available but missing locally
- **author** (LOW): local=`Raudenbush, Stephen W. and Bryk, Anthony S.` vs remote=`James A. Calvin` — author verdict=MISMATCH -- 2 local author(s) vs 1 remote -- different count
- **year** (MEDIUM): local=`2002` vs remote=`1994` — mismatch
- **journal** (MEDIUM): local=`(missing)` vs remote=`Technometrics` — missing locally
- **volume** (MEDIUM): local=`(missing)` vs remote=`36` — missing locally
- **number** (MEDIUM): local=`(missing)` vs remote=`1` — missing locally
- **pages** (MEDIUM): local=`(missing)` vs remote=`116-117` — missing locally
- **publisher** (MEDIUM): local=`SAGE Publications` vs remote=`Informa UK Limited` — mismatch

## Rempfler2016

- Source of remote metadata: `crossref:doi`
- **volume_format** (LOW): local=`9902 LNCS` vs remote=`(none found)` — volume is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)

## Ren2017

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Ren, Shaoqing and He, Kaiming and Girshick, Ross` vs remote=`Shaoqing Ren and Kaiming He and Ross Girshick and Jian Sun` — author verdict=PARTIAL_MATCH -- 3 local author(s) vs 4 remote -- different count

## Rodgers1988

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.2307/2685263` — DOI available but missing locally
- **pages** (MEDIUM): local=`59--66` vs remote=`59` — mismatch
- **publisher** (MEDIUM): local=`(missing)` vs remote=`JSTOR` — missing locally

## Romano2019

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Ronneberger2015

- Source of remote metadata: `crossref:doi`
- **address** (LOW): local=`(missing)` vs remote=`(none found)` — conference city missing -- add the city (or 'Virtual' if held remotely) via apply_decision.py

## Roques1973

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1139/v73-087` — DOI available but missing locally
- **author** (MEDIUM): local=`Roques, Bernard Pierre and Combirsson, Suzanne` vs remote=`Bernard Pierre Roques and Suzanne Combrisson` — author verdict=PARTIAL_MATCH -- author 2: local="Combirsson, Suzanne" vs remote="Suzanne Combrisson" (surname differs: "combirsson" vs "combrisson")
- **number** (MEDIUM): local=`(missing)` vs remote=`4` — missing locally
- **publisher** (MEDIUM): local=`(missing)` vs remote=`Canadian Science Publishing` — missing locally

## Ross2017

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1016/b978-0-44-343890-5.00032-2` — DOI available but missing locally
- **year** (MEDIUM): local=`2017` vs remote=`2027` — mismatch
- **journal** (MEDIUM): local=`(missing)` vs remote=`Introductory Statistics` — missing locally
- **pages** (MEDIUM): local=`(missing)` vs remote=`795-798` — missing locally
- **publisher** (MEDIUM): local=`Academic Press` vs remote=`Elsevier` — mismatch

## Rost2019

- Source of remote metadata: `crossref:doi`
- **title** (LOW): local=`Uncertainty: Ensembles Of Deep Neural Networks As Predictive Distribution For Regression` vs remote=`Radboud University Nijmegen` — titles substantially different -- possible wrong match

## Rousseeuw1993

- Source of remote metadata: `crossref:doi`
- **doi** (LOW): local=`10.2307/2291267` vs remote=`10.1080/01621459.1993.10476408` — DOI mismatch -- do not silently resolve

## Ruder2017

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Rudner2024

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Rumala2023

- Source of remote metadata: `crossref:doi`
- **address** (LOW): local=`(missing)` vs remote=`(none found)` — conference city missing -- add the city (or 'Virtual' if held remotely) via apply_decision.py
- **title** (LOW): local=`How You Split Matters: Data Leakage and Subject Characteristics Studies in Longitudinal Brain MRI Analysis` vs remote=`Clinical Image-Based Procedures, Fairness of AI in Medical Imaging, and Ethical and Philosophical Issues in Medical Imaging` — titles substantially different -- possible wrong match

## Rumelhart1986

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Rumelhart, David E and Hintont, Geoffrey E and Williams, Ronald J.` vs remote=`David E. Rumelhart and Geoffrey E. Hinton and Ronald J. Williams` — author verdict=PARTIAL_MATCH -- author 2: local="Hintont, Geoffrey E" vs remote="Geoffrey E. Hinton" (surname differs: "hintont" vs "hinton")

## Saeedan2021

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Saeedan, Mnahi Bin and Wang, Tom Kai Ming and Cremer, Paul and Wahadat, Ali R and Budde, Ricardo P. J. and Unai, Shinya and Pettersson, Gosta B and Bolen, Michael A` vs remote=`Mnahi Bin Saeedan and Tom Kai Ming Wang and Paul Cremer and Ali R. Wahadat and Ricardo P. J. Budde and Shinya Unai and Gosta B. Pettersson and Michael A. Bolen` — author verdict=PARTIAL_MATCH -- author 1: local="Saeedan, Mnahi Bin" vs remote="Mnahi Bin Saeedan" (surname differs: "saeedan" vs "bin saeedan")

## Saerens2002

- Source of remote metadata: `crossref:doi`
- **address** (LOW): local=`(missing)` vs remote=`(none found)` — conference city missing -- add the city (or 'Virtual' if held remotely) via apply_decision.py

## Safriel2005

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Saito2018

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1109/cvpr.2018.00392` — DOI available but missing locally
- **journal** (MEDIUM): local=`Proceedings of the 31st IEEE Conference on Computer Vision and Pattern Recognition` vs remote=`Proceedings of the 2018 IEEE/CVF Conference on Computer Vision and Pattern Recognition` — mismatch

## Saleh2019

- Source of remote metadata: `crossref:doi`
- **number_format** (LOW): local=`January` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)

## Santurkar2018

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Sarikaya2015

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Schmid2023

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Schmid, N. and Bruderer, S. and Paruzzo, F. and Fischetti, G. and Toscano, G. and Graf, D. and Fey, M. and Henrici, A. and Ziebart, V. and Hei\texttrademark{}ann, B. and Grabner, H. and Wegner, J. D. and Sigel, R. K.O. and Wilhelm, D.` vs remote=`N. Schmid and S. Bruderer and F. Paruzzo and G. Fischetti and G. Toscano and D. Graf and M. Fey and A. Henrici and V. Ziebart and B. Heitmann and H. Grabner and J.D. Wegner and R.K.O. Sigel and D. Wilhelm` — author verdict=PARTIAL_MATCH -- author 10: local="Hei\texttrademarkann, B." vs remote="B. Heitmann" (surname differs: "hei\texttrademarkann" vs "heitmann")

## Schober2018

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Schober, Patrick and Schwarte, Lothar A.` vs remote=`Patrick Schober and Christa Boer and Lothar A. Schwarte` — author verdict=PARTIAL_MATCH -- 2 local author(s) vs 3 remote -- different count

## Schroff2015

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1109/cvpr.2015.7298682` — DOI available but missing locally
- **author** (MEDIUM): local=`Schroff, Florian and Klaneichenko, Dmitry and Philbin, James` vs remote=`Florian Schroff and Dmitry Kalenichenko and James Philbin` — author verdict=PARTIAL_MATCH -- author 2: local="Klaneichenko, Dmitry" vs remote="Dmitry Kalenichenko" (surname differs: "klaneichenko" vs "kalenichenko")
- **journal** (MEDIUM): local=`Proceedings of the 28th IEEE Conference on Computer Vision and Pattern Recognition` vs remote=`Proceedings of the 2015 IEEE Conference on Computer Vision and Pattern Recognition` — mismatch
- **publisher** (MEDIUM): local=`OpenReview.net` vs remote=`IEEE` — mismatch

## Science2010

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Seeger1999

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1016/s0730-725x(99)00060-0` — DOI available but missing locally
- **publisher** (MEDIUM): local=`(missing)` vs remote=`Elsevier BV` — missing locally

## Services2025

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Shamaei2020

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Shamaei2021

- Source of remote metadata: `crossref:doi`
- **number_format** (LOW): local=`Biostec` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)
- **address** (LOW): local=`(missing)` vs remote=`(none found)` — conference city missing -- add the city (or 'Virtual' if held remotely) via apply_decision.py
- **author** (MEDIUM): local=`Shamaei, Amirmohammad and Star{\v{c}}ukov{\'{a}}, Jana and {Zenon Star{\v{c}}uk}, Z. S.` vs remote=`Amirmohammad Shamaei and Jana Starčuková and Zenon Starčuk Jr.` — author verdict=PARTIAL_MATCH -- author 3: local="Zenon Starčuk, Z. S." vs remote="Zenon Starčuk Jr." (surname differs: "zenon starčuk" vs "jr.")

## Shamaei2023

- Source of remote metadata: `crossref:doi`
- **number_format** (LOW): local=`October 2022` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)

## Shang2016

- Source of remote metadata: `none`
- **address** (LOW): local=`(missing)` vs remote=`(none found)` — conference city missing -- add the city (or 'Virtual' if held remotely) via apply_decision.py
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Shang2024

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1093/psyrad/kkae013` — DOI available but missing locally
- **publisher** (MEDIUM): local=`Oxford University Press` vs remote=`OUP` — mismatch

## Shapiro1965

- Source of remote metadata: `crossref:doi`
- **number_format** (LOW): local=`3/4` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)

## Shazeer2017

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Shen2016

- Source of remote metadata: `crossref:doi`
- **title** (MEDIUM): local=`Automatic segmentation of abdominal organs and adipose tissue compar\texttrademark{}ents in water-fat MRI: Application to weight-loss in obesity` vs remote=`Automatic segmentation of abdominal organs and adipose tissue compartments in water-fat MRI: Application to weight-loss in obesity` — titles differ beyond formatting

## Shrout1979

- Source of remote metadata: `crossref:doi`
- **doi** (LOW): local=`10.1037//0033-2909.86.2.420` vs remote=`10.1037/0033-2909.86.2.420` — DOI mismatch -- do not silently resolve

## Siam2018

- Source of remote metadata: `crossref:doi`
- **volume_format** (LOW): local=`2018-March` vs remote=`(none found)` — volume is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)

## Silveira2024

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`{Panse Silveira}, Paulo Sergio and Vieira, Joaquim Edson and {de Oliveira Siqueira}, Jos{\'{e}}` vs remote=`Paulo Sergio Panse Silveira and Joaquim Edson Vieira and José de Oliveira Siqueira` — author verdict=PARTIAL_MATCH -- author 1: local="Panse Silveira, Paulo Sergio" vs remote="Paulo Sergio Panse Silveira" (surname differs: "panse silveira" vs "silveira"); author 3: local="de Oliveira Siqueira, José" vs remote="José de Oliveira Siqueira" (surname differs: "de oliveira siqueira" vs "siqueira")

## Simonyan2014

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Simonyan2015

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Sitzmann2020

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Smirnov1939

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Smirnov1939a

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Smirnov1948

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1214/aoms/1177730256` — DOI available but missing locally

## Smith2023

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Snedecor1937

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Snoek2015

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Soher1996

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Soher, Brian J and Ziji, Peter C M Van and Duyn, Jeffrey H and Barker, Peter B` vs remote=`Brian J. Soher and Peter C. M. van Zijl and Jeffrey H. Duyn and Peter B. Barker` — author verdict=PARTIAL_MATCH -- author 2: local="Ziji, Peter C M Van" vs remote="Peter C. M. van Zijl" (surname differs: "ziji" vs "van zijl")

## Soher2011

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1002/mrm.29686` — DOI available but missing locally
- **author** (MEDIUM): local=`Soher, B J and Semanchuk, P and Todd, D and Steinberg, J and Young, K` vs remote=`Brian J. Soher and Philip Semanchuk and David Todd and Xiao Ji and Dinesh Deelchand and James Joers and Gulin Oz and Karl Young` — author verdict=PARTIAL_MATCH -- 5 local author(s) vs 8 remote -- different count
- **year** (MEDIUM): local=`2011` vs remote=`2023` — mismatch
- **journal** (MEDIUM): local=`Proc. Intl. Soc. Mag. Reson. Med.` vs remote=`Magnetic Resonance in Medicine` — mismatch
- **volume** (MEDIUM): local=`(missing)` vs remote=`90` — missing locally
- **number** (MEDIUM): local=`(missing)` vs remote=`3` — missing locally
- **pages** (MEDIUM): local=`(missing)` vs remote=`823-838` — missing locally
- **publisher** (MEDIUM): local=`(missing)` vs remote=`Wiley` — missing locally

## Soher2023

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Soher, Brian J and Semanchuk, Philip and Todd, David and Ji, Xiao` vs remote=`Brian J. Soher and Philip Semanchuk and David Todd and Xiao Ji and Dinesh Deelchand and James Joers and Gulin Oz and Karl Young` — author verdict=PARTIAL_MATCH -- 4 local author(s) vs 8 remote -- different count

## Sohn2020

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Songeon2023

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Songeon, Julien and Courvoisier, S{\'{e}}bastien and Xin, Lijing and Agius, Thomas and Longchamp, Alban and Lazeyras, Fran{\c{c}}ois and Klauser, Antoine` vs remote=`Julien Songeon and Sébastien Courvoisier and Lijing Xin and Thomas Agius and Oscar Dabrowski and Alban Longchamp and François Lazeyras and Antoine Klauser` — author verdict=PARTIAL_MATCH -- 7 local author(s) vs 8 remote -- different count

## Sotgia2008

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Sotgia, Salvatore and Zinellu, Angelo and Pinna, Aime and Deiana, Luca and Carru, Ciriaco` vs remote=`Salvatore Sotgia and Angelo Zinellu and Gerard Aime Pinna and Luca Deiana and Ciriaco Carru` — author verdict=LIKELY_MATCH -- author 3: local="Pinna, Aime" vs remote="Gerard Aime Pinna" (given-name initials differ: a vs ga)

## Springenberg2015

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Srivastava2014

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Starcuk2009

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Star{\v{c}}uk, Zenon and Star{\v{c}}ukov, Jana and {\v{S}}trb\v{a}k, Oliver and Graveron-Demilly, Danielle` vs remote=`Zenon Starčuk and Jana Starčuková and Oliver Štrbák and Danielle Graveron-Demilly` — author verdict=PARTIAL_MATCH -- author 2: local="Starčukov, Jana" vs remote="Jana Starčuková" (surname differs: "starčukov" vs "starčuková"); author 3: local="Štrbǎk, Oliver" vs remote="Oliver Štrbák" (surname differs: "štrbǎk" vs "štrbák")

## Stefan2009

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Stefan, D. and Cesare, F. Di and Andrasescu, A. and Popa, E. and Lazariev, A. and Vescovo, E. and Strbak, O. and Williams, S. and Starcuk, Z. and Cabanas, M. and {Van Ormondt}, D. and Graveron-Demilly, D.` vs remote=`D Stefan and F Di Cesare and A Andrasescu and E Popa and A Lazariev and E Vescovo and O Strbak and S Williams and Z Starcuk and M Cabanas and D van Ormondt and D Graveron-Demilly` — author verdict=PARTIAL_MATCH -- author 2: local="Cesare, F. Di" vs remote="F Di Cesare" (surname differs: "cesare" vs "di cesare")

## Steiner2022

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Sudre2017

- Source of remote metadata: `crossref:doi`
- **address** (LOW): local=`(missing)` vs remote=`(none found)` — conference city missing -- add the city (or 'Virtual' if held remotely) via apply_decision.py
- **title** (LOW): local=`Generalised Dice Overlap as a Deep Learning Loss Function for Highly Unbalanced Segmentations` vs remote=`Deep Learning in Medical Image Analysis and Multimodal Learning for Clinical Decision Support` — titles substantially different -- possible wrong match

## Sugiyama2007

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Sugiyama2012

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Sun2016

- Source of remote metadata: `crossref:doi`
- **title** (LOW): local=`Deep CORAL: Correlation Alignment for Deep Domain Adaptation` vs remote=`Computer Vision – ECCV 2016 Workshops` — titles substantially different -- possible wrong match

## Sutskever2013

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Swanberg2021

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Swanberg2024

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.58530/2024/2985` — DOI available but missing locally
- **journal** (MEDIUM): local=`Proceedings of the 32nd Annual Meeting of the International Society of Magnetic Resonance in Medicine` vs remote=`Proceedings of the ISMRM Annual Meeting` — mismatch
- **publisher** (MEDIUM): local=`(missing)` vs remote=`ISMRM` — missing locally

## Szegedy2015

- Source of remote metadata: `crossref:doi`
- **address** (LOW): local=`(missing)` vs remote=`(none found)` — conference city missing -- add the city (or 'Virtual' if held remotely) via apply_decision.py
- **author** (MEDIUM): local=`Szegedy, Christian and Liu, Wei and Sermanet, Pierre and Reed, Scott and Anguelov, Dragomir and Erhan, Dumitru and Vanhoucke, Vincent and Rabinovich, Andrew` vs remote=`Christian Szegedy and Wei Liu and Yangqing Jia and Pierre Sermanet and Scott Reed and Dragomir Anguelov and Dumitru Erhan and Vincent Vanhoucke and Andrew Rabinovich` — author verdict=PARTIAL_MATCH -- 8 local author(s) vs 9 remote -- different count

## Szegedy2016

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Szegedy, Christian and Vanhoucke, Vincent and Shlens, Jon` vs remote=`Christian Szegedy and Vincent Vanhoucke and Sergey Ioffe and Jon Shlens and Zbigniew Wojna` — author verdict=PARTIAL_MATCH -- 3 local author(s) vs 5 remote -- different count

## Tal2012

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Tal2020

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Tancik2020

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Tarvainen2017

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Tay2021

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Techniques2023

- Source of remote metadata: `crossref:doi`
- **title** (LOW): local=`Techniques for Neurological Disorders` vs remote=`Advances in the Diagnosis and Evaluation of Disabling Physical Health Conditions` — titles substantially different -- possible wrong match

## Theil1950

- Source of remote metadata: `crossref:query`
- **address** (LOW): local=`(missing)` vs remote=`(none found)` — conference city missing -- add the city (or 'Virtual' if held remotely) via apply_decision.py
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1007/978-94-011-2546-8_20` — DOI available but missing locally
- **title** (MEDIUM): local=`A Rank-Invariant Method of Linear and Ploynomial Regression Analsys` vs remote=`A Rank-Invariant Method of Linear and Polynomial Regression Analysis` — titles differ beyond formatting
- **year** (MEDIUM): local=`1950` vs remote=`1992` — mismatch
- **journal** (MEDIUM): local=`Proceedings of the Royal Netherlands Academy of Sciences` vs remote=`Proceedings of the Advanced Studies in Theoretical and Applied Econometrics` — mismatch
- **pages** (MEDIUM): local=`386--392` vs remote=`345-381` — mismatch
- **publisher** (MEDIUM): local=`(missing)` vs remote=`Springer Netherlands` — missing locally

## Tirelli1998

- Source of remote metadata: `crossref:doi`
- **number_format** (LOW): local=`3A` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)

## Tka2001

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Tk{\'{a}}, Ivan and Andersen, Peter and Adriany, Gregor and Merkle, Hellmut and Uurbil, K{\^{a}}mil and Gruetter, Rolf` vs remote=`Ivan Tkáč and Peter Andersen and Gregor Adriany and Hellmut Merkle and Kâmil Uǧurbil and Rolf Gruetter` — author verdict=PARTIAL_MATCH -- author 1: local="Tká, Ivan" vs remote="Ivan Tkáč" (surname differs: "tká" vs "tkáč"); author 5: local="Uurbil, Kâmil" vs remote="Kâmil Uǧurbil" (surname differs: "uurbil" vs "uǧurbil")

## Tkavc1999

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1002/(sici)1522-2594(199904)41:4<649::aid-mrm2>3.0.co;2-g` — DOI available but missing locally
- **author** (MEDIUM): local=`Tk{\'a}{\v{c}}, Ivan and Star{\v{c}}uk, Z and Choi, I-Y and Gruetter, R` vs remote=`I. Tk�? and Z. Star?uk and I.-Y. Choi and R. Gruetter` — author verdict=PARTIAL_MATCH -- author 1: local="Tkáč, Ivan" vs remote="I. Tk�?" (surname differs: "tkáč" vs "tk�?"); author 2: local="Starčuk, Z" vs remote="Z. Star?uk" (surname differs: "starčuk" vs "star?uk")
- **journal** (MEDIUM): local=`Magnetic Resonance in Medicine: An Official Journal of the International Society for Magnetic Resonance in Medicine` vs remote=`Magnetic Resonance in Medicine` — mismatch
- **publisher** (MEDIUM): local=`Wiley Online Library` vs remote=`Wiley` — mismatch

## Tomani2022

- Source of remote metadata: `crossref:doi`
- **title** (LOW): local=`Parameterized Temperature Scaling for Boosting the Expressive Power in Post-Hoc Uncertainty Calibration` vs remote=`Computer Vision – ECCV 2022` — titles substantially different -- possible wrong match

## Touvron2020

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Trabelsi2018

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Traber2006

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Tr{\"{a}}ber, Frank and Kucinski, Thomas and Ende, Gabriele and Schild, Hans H and Jessen, Frank` vs remote=`Frank Träber and Wolfgang Block and Nikolaus Freymann and Okan Gür and Thomas Kucinski and Thilo Hammen and Gabriele Ende and Ulrich Pilatus and Harald Hampel and Hans H. Schild and Reinhard Heun and Frank Jessen` — author verdict=PARTIAL_MATCH -- 5 local author(s) vs 12 remote -- different count

## Tran2017

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Tsipras2019

- Source of remote metadata: `crossref:doi`
- **title** (LOW): local=`Robustness May be at Odds with Accuracy` vs remote=`Notes for the R. M. O. of an Infantry Unit` — titles substantially different -- possible wrong match
- **author** (LOW): local=`Tsipras, Dimitris and Santurkar, Shibani and Engstrom, Logan and Turner, Alexander and Madry, Aleksander` vs remote=`&NA; &NA;` — author verdict=MISMATCH -- 5 local author(s) vs 1 remote -- different count

## Tsoumakas2009

- Source of remote metadata: `crossref:doi`
- **title** (LOW): local=`Multi-Label Classification: An Overview` vs remote=`Multi-Label Classification` — titles substantially different -- possible wrong match

## Tukey1977

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1093/oso/9780190222055.003.0002` — DOI available but missing locally
- **author** (MEDIUM): local=`Tukey, John W.` vs remote=`Brian D. Haig` — author verdict=PARTIAL_MATCH -- author 1: local="Tukey, John W." vs remote="Brian D. Haig" (surname differs: "tukey" vs "haig")
- **year** (MEDIUM): local=`1977` vs remote=`2018` — mismatch
- **journal** (MEDIUM): local=`(missing)` vs remote=`Oxford Scholarship Online` — missing locally
- **publisher** (MEDIUM): local=`Pearson` vs remote=`Oxford University Press` — mismatch

## Turco2024

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1002/mrm.30084` — DOI available but missing locally
- **journal** (MEDIUM): local=`Magnetic resonance in medicine` vs remote=`Magnetic Resonance in Medicine` — mismatch
- **publisher** (MEDIUM): local=`Wiley Online Library` vs remote=`Wiley` — mismatch

## Turco2026

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1002/mrm.70031` — DOI available but missing locally
- **publisher** (MEDIUM): local=`Wiley Online Library` vs remote=`Wiley` — mismatch

## Ugurbil2014

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`U{\u{g}}urbil, Kamil` vs remote=`Kamil Ugurbil` — author verdict=PARTIAL_MATCH -- author 1: local="U\ugurbil, Kamil" vs remote="Kamil Ugurbil" (surname differs: "u\ugurbil" vs "ugurbil")

## Ulas2019

- Source of remote metadata: `crossref:doi`
- **number_format** (LOW): local=`JAN` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)
- **title** (LOW): local=`Parameters: Application to stroke dynamic contrast-enhanced MRI` vs remote=`Convolutional Neural Networks for Direct Inference of Pharmacokinetic Parameters: Application to Stroke Dynamic Contrast-Enhanced MRI` — titles substantially different -- possible wrong match
- **author** (MEDIUM): local=`Ulas, Cagdas and Das, Dhritiman and Thrippleton, Michael J. and {Vald{\'{e}}s Hern{\'{a}}ndez}, Maria del C. and Armitage, Paul A. and Makin, Stephen D. and Wardlaw, Joanna M. and Menze, Bjoern H.` vs remote=`Cagdas Ulas and Dhritiman Das and Michael J. Thrippleton and Maria del C. Valdés Hernández and Paul A. Armitage and Stephen D. Makin and Joanna M. Wardlaw and Bjoern H. Menze` — author verdict=PARTIAL_MATCH -- author 4: local="Valdés Hernández, Maria del C." vs remote="Maria del C. Valdés Hernández" (surname differs: "valdés hernández" vs "hernández")

## Ulyanov2016

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Unavailable2011

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Unavilable2012

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## VanEssen2013

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Van Essen, David C. and Smith, Stephen M. and Barch, Deanna M. and Behrens, Timothy E. J. and Yacoub, Essa and Ugurbil, Kamil and {WU-Minn HCP Consortium}` vs remote=`David C. Van Essen and Stephen M. Smith and Deanna M. Barch and Timothy E.J. Behrens and Essa Yacoub and Kamil Ugurbil` — author verdict=PARTIAL_MATCH -- 7 local author(s) vs 6 remote -- different count

## VanHasselt2016

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## VanHoutum2021

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`van Houtum, Quincy (.Q.). and {Mohamed Hoesein}, Firdaus (.F.A.A.). and Verhoeff, Joost (.J.J.C.). and van Rossum, Peter (.P.S.N.). and van Lindert, Anne (.A.S.R.). and van der Velden, Tijl (.T.A.). and van der Kemp, Wybe (.W.J.M.). and Klomp, Dennis (.D.W.J.). and {Arteaga de Castro}, Catalina (.C.S.).` vs remote=`Quincy (.Q.). van Houtum and Firdaus (.F.A.A.). Mohamed Hoesein and Joost (.J.J.C.). Verhoeff and Peter (.P.S.N.). van Rossum and Anne (.A.S.R.). van Lindert and Tijl (.T.A.). van der Velden and Wybe (.W.J.M.). van der Kemp and Dennis (.D.W.J.). Klomp and Catalina (.C.S.). Arteaga de Castro` — author verdict=PARTIAL_MATCH -- author 2: local="Mohamed Hoesein, Firdaus (.F.A.A.)." vs remote="Firdaus (.F.A.A.). Mohamed Hoesein" (surname differs: "mohamed hoesein" vs "hoesein"); author 9: local="Arteaga de Castro, Catalina (.C.S.)." vs remote="Catalina (.C.S.). Arteaga de Castro" (surname differs: "arteaga de castro" vs "de castro")

## VandeSande2023

- Source of remote metadata: `crossref:doi`
- **title** (MEDIUM): local=`A Review of Machine Learning Applications for the Proton Magnetic Resonance Spectroscopy Workflow` vs remote=`A review of machine learning applications for the proton MR spectroscopy workflow` — titles differ beyond formatting

## VandeSande2024

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.58530/2024/2235` — DOI available but missing locally
- **journal** (MEDIUM): local=`Proceedings of the 32nd Annual Meeting of the International Society for Magnetic Resonance in Medicine` vs remote=`Proceedings of the ISMRM Annual Meeting` — mismatch

## VandeSande2025

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.58530/2025/2934` — DOI available but missing locally
- **author** (MEDIUM): local=`van de Sande, D M J and Gudmundson, A T and Murali-Manohar, S and Davies-Jenkins, C W and Simicic, D and Simegn, G and {\"{O}}zdemi, İ and Amirrajab, S and Merkofer, J P and Z{\"{o}}llner, H J and Oeltzschner, G and Edden, R A E` vs remote=`Dennis van de Sande and Aaron Gudmundson and Christopher Davies-Jenkins and Dunja Simicic and Gizeaddis Simegn and Ipek Özdemir and Sina Amirrajab and Julian Merkofer and Helge Zöllner and Georg Oeltzschner and Richard Edden` — author verdict=PARTIAL_MATCH
- **journal** (MEDIUM): local=`arXiv` vs remote=`ISMRM Annual Meeting` — mismatch
- **publisher** (MEDIUM): local=`(missing)` vs remote=`ISMRM` — missing locally

## VandeSande2026

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.58530/2025/2934` — DOI available but missing locally
- **author** (MEDIUM): local=`Dennis M. J. van de Sande and Aaron T. Gudmundson and Saipavitra Murali-Manohar and Christopher W. Davies-Jenkins and Dunja Simicic and Gashaw Simegn and İpek Özdemir and Sina Amirrajab and Julian P. Merkofer and Helge J. Zöllner and Georg Oeltzschner and Richard A. E. Edden` vs remote=`Dennis van de Sande and Aaron Gudmundson and Christopher Davies-Jenkins and Dunja Simicic and Gizeaddis Simegn and Ipek Özdemir and Sina Amirrajab and Julian Merkofer and Helge Zöllner and Georg Oeltzschner and Richard Edden` — author verdict=PARTIAL_MATCH -- 12 local author(s) vs 11 remote -- different count
- **journal** (MEDIUM): local=`Magnetic Resonance in Medicine` vs remote=`ISMRM Annual Meeting` — mismatch
- **publisher** (MEDIUM): local=`(missing)` vs remote=`ISMRM` — missing locally

## VandenOord2018

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Vaswani2017

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Vaswani2017a

- Source of remote metadata: `none`
- **volume_format** (LOW): local=`2017-Decem` vs remote=`(none found)` — volume is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Verma2020

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Vinyals2015

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Voelker2019

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Volpi2018

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Wager2013

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Walpole2012

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Wang2017

- Source of remote metadata: `crossref:doi`
- **volume_format** (LOW): local=`2017-January` vs remote=`(none found)` — volume is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)
- **address** (LOW): local=`(missing)` vs remote=`(none found)` — conference city missing -- add the city (or 'Virtual' if held remotely) via apply_decision.py

## Wang2020a

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Wang2021

- Source of remote metadata: `crossref:query`
- **volume_format** (LOW): local=`XX` vs remote=`(none found)` — volume is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)
- **number_format** (LOW): local=`Xx` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1109/tpami.2022.3203630` — DOI available but missing locally
- **year** (MEDIUM): local=`2021` vs remote=`2022` — mismatch
- **journal** (MEDIUM): local=`(missing)` vs remote=`IEEE Transactions on Pattern Analysis and Machine Intelligence` — missing locally
- **publisher** (MEDIUM): local=`(missing)` vs remote=`IEEE` — missing locally

## Wang2023b

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Wang, Wenjun and Zhurbenko, Vitaliy and S{\'{a}}nchez-Heredia, Juan Diego and Ardenkj{\ae}r-Larsen, Jan Henrik` vs remote=`Wenjun Wang and Vitaliy Zhurbenko and Juan Diego Sánchez‐Heredia and Jan Henrik Ardenkjær‐Larsen` — author verdict=PARTIAL_MATCH -- author 4: local="Ardenkj\aer-Larsen, Jan Henrik" vs remote="Jan Henrik Ardenkjær‐Larsen" (surname differs: "ardenkj\aer-larsen" vs "ardenkjær-larsen")

## Wasserstein2019

- Source of remote metadata: `crossref:doi`
- **number_format** (LOW): local=`sup1` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)

## Watson2021

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Weber2018

- Source of remote metadata: `none`
- **number_format** (LOW): local=`NeurIPS` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Wei2021

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1109/cvpr46437.2021.01637` — DOI available but missing locally
- **journal** (MEDIUM): local=`Proceedings of the 34th International Conference on Computer Vision and Pattern Recognition` vs remote=`Proceedings of the 2021 IEEE/CVF Conference on Computer Vision and Pattern Recognition` — mismatch
- **pages** (MEDIUM): local=`16643--16653` vs remote=`16638-16648` — mismatch

## Weiser2025

- Source of remote metadata: `crossref:doi`
- **number_format** (LOW): local=`February` vs remote=`(none found)` — number is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)

## Wester1999

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Weybright2005

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Weybright, Patrick and Sundgren, Pia C and Maly, Pavel and {Gomez Hassan}, Diana and Nan, Bin and Rohrer, Suzan and Junck, Larry` vs remote=`Patrick Weybright and Pia C. Sundgren and Pavel Maly and Diana Gomez Hassan and Bin Nan and Suzan Rohrer and Larry Junck` — author verdict=PARTIAL_MATCH -- author 4: local="Gomez Hassan, Diana" vs remote="Diana Gomez Hassan" (surname differs: "gomez hassan" vs "hassan"); author 5: local="Nan, Bin" vs remote="Bin Nan" (surname differs: "nan" vs "bin nan")

## Wilcoxon1945

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.2307/3001968` — DOI available but missing locally
- **pages** (MEDIUM): local=`80--83` vs remote=`80` — mismatch
- **publisher** (MEDIUM): local=`(missing)` vs remote=`JSTOR` — missing locally

## Wilson2017

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Wright2021

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Wu2024

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Wu2026

- Source of remote metadata: `crossref:doi`
- **title** (LOW): local=`Q-MRS: A Deep Learning Framework for Quantitative Magnetic Resonance Spectra Analysis` vs remote=`Q‐MRS: Quantitative Magnetic Resonance Spectral Analysis Using Deep Learning` — titles substantially different -- possible wrong match

## Wulfmeier2015

- Source of remote metadata: `crossref:doi`
- **isbn_format** (LOW): local=`9781577353683 (ISBN)` vs remote=`(none found)` — isbn contains hyphens/spaces but isn't a single clean ISBN/ISSN once stripped (multiple values, '(Print)'/'(Electronic)'/'(Linking)' annotations, or similar) -- review manually rather than risk mangling it
- **title** (LOW): local=`Maximum Entropy Deep Inverse Reinforcement Learning` vs remote=`Online DC Optimization for Online Binary Linear Classification` — titles substantially different -- possible wrong match
- **author** (MEDIUM): local=`Wulfmeier, Markus and Ondruska, Peter and Posner, Ingmar` vs remote=`Ho Vinh Thanh and Le Thi Hoai An and Bui Dinh Chien` — author verdict=PARTIAL_MATCH -- author 1: local="Wulfmeier, Markus" vs remote="Ho Vinh Thanh" (surname differs: "wulfmeier" vs "thanh"); author 2: local="Ondruska, Peter" vs remote="Le Thi Hoai An" (surname differs: "ondruska" vs "an"); author 3: local="Posner, Ingmar" vs remote="Bui Dinh Chien" (surname differs: "posner" vs "chien")

## Xiao2020

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Xiao, Liang and Xu, Jiaolong and Zhao, Dawei and Wang, Zhiyu and Wang, Li and Nie, Yiming and Dai, Bin` vs remote=`Liang Xiao and Jiaolong Xu and Dawei Zhao and Zhiyu Wang and Li Wang and Yiming Nie and Bin Dai` — author verdict=PARTIAL_MATCH -- author 7: local="Dai, Bin" vs remote="Bin Dai" (surname differs: "dai" vs "bin dai")

## Xiao2021

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Xiao, Linfang and Xie, Linshan and Liu, Yilong and Yi, Zheyuan and Zhao, Yujiao and Leong, Alex T L and Wu, Ed X` vs remote=`Linfang Xiao and Yilong Liu and Zheyuan Yi and Yujiao Zhao and Linshan Xie and Peibei Cao and Alex T. L. Leong and Ed X. Wu` — author verdict=PARTIAL_MATCH -- 7 local author(s) vs 8 remote -- different count

## Xie2017

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Xie, Saining and Girshick, Ross and Doll{\'{a}}r, Piotr and Tu, Zhuowen and He, Kaiming` vs remote=`Saining Xie and Ross Girshick and Piotr Dollar and Zhuowen Tu and Kaiming He` — author verdict=PARTIAL_MATCH -- author 3: local="Dollár, Piotr" vs remote="Piotr Dollar" (surname differs: "dollár" vs "dollar")

## Xiong2020

- Source of remote metadata: `none`
- **volume_format** (LOW): local=`PartF16814` vs remote=`(none found)` — volume is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Xu2019

- Source of remote metadata: `crossref:doi`
- **title** (LOW): local=`A Review of Self-supervised Learning Methods in the Field of Medical Image Analysis` vs remote=`Combined Appetency and Upselling Prediction Scheme in Telecommunication Sector Using Support Vector Machines` — titles substantially different -- possible wrong match
- **author** (LOW): local=`Xu, Jiashu` vs remote=`Lian-Ying Zhou and Daniel M. Amoh and Louis K. Boateng and Andrews A. Okine` — author verdict=MISMATCH -- 1 local author(s) vs 4 remote -- different count

## Xu2020

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Xu2022

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1016/j.patcog.2023.109347` — DOI available but missing locally
- **year** (MEDIUM): local=`2022` vs remote=`2023` — mismatch
- **journal** (MEDIUM): local=`(missing)` vs remote=`Pattern Recognition` — missing locally
- **volume** (MEDIUM): local=`(missing)` vs remote=`137` — missing locally
- **pages** (MEDIUM): local=`(missing)` vs remote=`109347` — missing locally
- **publisher** (MEDIUM): local=`(missing)` vs remote=`Elsevier BV` — missing locally

## Xu2025

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Xu, Sijie and Zong, Shenyan and Zhao, Yueran and Wang, He and Mei, Chang-sheng and Shen, Guofeng` vs remote=`Sijie Xu and Shenyan Zong and Chang‐Sheng Mei and Guofeng Shen and Yueran Zhao and He Wang` — author verdict=PARTIAL_MATCH -- author 3: local="Zhao, Yueran" vs remote="Chang‐Sheng Mei" (surname differs: "zhao" vs "mei"); author 4: local="Wang, He" vs remote="Guofeng Shen" (surname differs: "wang" vs "shen"); author 5: local="Mei, Chang-sheng" vs remote="Yueran Zhao" (surname differs: "mei" vs "zhao"); author 6: local="Shen, Guofeng" vs remote="He Wang" (surname differs: "shen" vs "wang")

## Xue2016

- Source of remote metadata: `crossref:doi`
- **address** (LOW): local=`(missing)` vs remote=`(none found)` — conference city missing -- add the city (or 'Virtual' if held remotely) via apply_decision.py

## Yan2020

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Yan, Wenjun and Wang, Yuanyuan` vs remote=`Wenjun Yan and Lu Huang and Liming Xia and Shengjia Gu and Fuhua Yan and Yuanyuan Wang and Qian Tao` — author verdict=PARTIAL_MATCH -- 2 local author(s) vs 7 remote -- different count

## Yang1978

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Yong2020

- Source of remote metadata: `crossref:doi`
- **volume_format** (LOW): local=`12357 LNCS` vs remote=`(none found)` — volume is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)

## Yoshida2017

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Yosinski2014

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## You2019

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Yu2024

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Yun2019

- Source of remote metadata: `crossref:doi`
- **volume_format** (LOW): local=`2019-Octob` vs remote=`(none found)` — volume is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)
- **title** (MEDIUM): local=`Cu\texttrademark{}ix: Regularization strategy to train strong classifiers with localizable features` vs remote=`CutMix: Regularization Strategy to Train Strong Classifiers With Localizable Features` — titles differ beyond formatting
- **author** (MEDIUM): local=`Yun, Sangdoo and Han, Dongyoon and Chun, Sanghyuk and Oh, Seong Joon and Choe, Junsuk and Yoo, Youngjoon` vs remote=`Sangdoo Yun and Dongyoon Han and Sanghyuk Chun and Seong Joon Oh and Youngjoon Yoo and Junsuk Choe` — author verdict=PARTIAL_MATCH -- author 5: local="Choe, Junsuk" vs remote="Youngjoon Yoo" (surname differs: "choe" vs "yoo"); author 6: local="Yoo, Youngjoon" vs remote="Junsuk Choe" (surname differs: "yoo" vs "choe")

## Zagoruyko2016

- Source of remote metadata: `crossref:doi`
- **address** (LOW): local=`(missing)` vs remote=`(none found)` — conference city missing -- add the city (or 'Virtual' if held remotely) via apply_decision.py

## Zhang2017

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Zhang, Ling and Lu, Le and Summers, Ronald M and Yao, Jianhua` vs remote=`Ling Zhang and Le Lu and Ronald M. Summers and Electron Kebebew and Jianhua Yao` — author verdict=PARTIAL_MATCH -- 4 local author(s) vs 5 remote -- different count

## Zhang2018

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Zhang2019

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Zhang2019a

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Zhang2020

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Zhang2023

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Zhang2024

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Zhao2016

- Source of remote metadata: `none`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Zhong2025

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Zhong, Yingyi and Zhixian, Zhou` vs remote=`Yingyi Zhong and Wen’an Zhou and Zhixian Wang` — author verdict=PARTIAL_MATCH -- 2 local author(s) vs 3 remote -- different count

## Zhou2021

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Zhou, Hongyu and Cheng, Chuanli and Peng, Hao and Liu, Xin and Zheng, Hairong and Zou, Chao` vs remote=`Hongyu Zhou and Chuanli Cheng and Hao Peng and Dong Liang and Xin Liu and Hairong Zheng and Chao Zou` — author verdict=PARTIAL_MATCH -- 6 local author(s) vs 7 remote -- different count

## Zhou2023

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Zhou, Kaiyang and Liu, Ziwei and Qiao, Yu and Xiang, Tao and Loy, Chen Change and Member, Senior` vs remote=`Kaiyang Zhou and Ziwei Liu and Yu Qiao and Tao Xiang and Chen Change Loy` — author verdict=PARTIAL_MATCH -- 6 local author(s) vs 5 remote -- different count

## Zhu2017

- Source of remote metadata: `crossref:doi`
- **author** (MEDIUM): local=`Zhu, Jun-yan and Park, Taesung and Efros, Alexei A and Ai, Berkeley and Berkeley, U C` vs remote=`Jun-Yan Zhu and Taesung Park and Phillip Isola and Alexei A. Efros` — author verdict=PARTIAL_MATCH -- 5 local author(s) vs 4 remote -- different count

## Zhu2022

- Source of remote metadata: `crossref:doi`
- **volume_format** (LOW): local=`2022-May` vs remote=`(none found)` — volume is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)

## Zhu2024

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## Zhuang2019

- Source of remote metadata: `crossref:doi`
- **address** (LOW): local=`(missing)` vs remote=`(none found)` — conference city missing -- add the city (or 'Virtual' if held remotely) via apply_decision.py
- **title** (LOW): local=`Self-supervised Feature Learning for 3D Medical Images by Playing a Rubik's` vs remote=`Medical Image Computing and Computer Assisted Intervention – MICCAI 2019` — titles substantially different -- possible wrong match

## Zografos2016

- Source of remote metadata: `crossref:doi`
- **volume_format** (LOW): local=`9601 LNCS` vs remote=`(none found)` — volume is not purely numeric -- verify the correct value, or leave as-is if it's intentionally non-numeric (a supplement issue, an LNCS volume suffix, etc.)

## Zollner2020

- Source of remote metadata: `crossref:doi`
- **title** (MEDIUM): local=`Agreement between different linear-combination modelling algorithms for short-TE proton spectra` vs remote=`Comparison of different linear-combination modelling algorithms for short-TE proton spectra` — titles differ beyond formatting

## Zollner2023

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.58530/2023/5259` — DOI available but missing locally
- **journal** (MEDIUM): local=`Proceedings of the 31st Annual Meeting of the International Society for Magnetic Resonance in Medicine` vs remote=`Proceedings of the ISMRM Annual Meeting` — mismatch
- **publisher** (MEDIUM): local=`(missing)` vs remote=`ISMRM` — missing locally

## ds006812:1.0.1

- Source of remote metadata: `crossref:doi`
- **lookup** (LOW): local=`(missing)` vs remote=`no_match_found` — could not retrieve remote metadata

## mw:nutation

- Source of remote metadata: `crossref:query`
- **doi** (MEDIUM): local=`(missing)` vs remote=`10.1007/springerreference_20048` — DOI available but missing locally
- **journal** (MEDIUM): local=`Merriam-Webster.com Dictionary` vs remote=`SpringerReference` — mismatch
- **publisher** (MEDIUM): local=`(missing)` vs remote=`Springer-Verlag` — missing locally

## Cross-entry issues

- **duplicate_doi**: Marchese2008, Lipkova2018 — DOI 10.1073/pnas.xxxxxxxxxx used by 2 entries
- **duplicate_doi**: Choi2020, Choi2021 — DOI 10.1002/nbm.4411 used by 2 entries
- **duplicate_title**: DeGraaf2007, DeGraaf2018 — Titles 1.00 similar
- **duplicate_title**: Meyerspeer2020, Krssak2021 — Titles 0.96 similar
- **duplicate_title**: Krizhevsky2017, Krizhevsky2012 — Titles 1.00 similar
- **duplicate_title**: Soher2011, Soher2023 — Titles 1.00 similar
- **duplicate_title**: Marchese2008, Lipkova2018 — Titles 1.00 similar
- **duplicate_title**: Jay2017, Zhu2017 — Titles 1.00 similar
- **duplicate_title**: Choi2020, Choi2021 — Titles 1.00 similar
- **duplicate_title**: Landheer2019b, Landheer2019a — Titles 0.96 similar
- **duplicate_title**: LeCun2015, Goodfellow2016 — Titles 1.00 similar
- **duplicate_title**: Shamaei2025, Shamaei2026 — Titles 1.00 similar
- **duplicate_title**: Wu2024, Wu2026 — Titles 1.00 similar
- **duplicate_title**: Bablok1984, Bablok1988a — Titles 1.00 similar

