---
title: Định luật khí lí tưởng
source: content/T1-thermal-physics/02-the-ideal-gas/02-gas-ideal-law.md
source_hash: "62801f1a"
translator: agent
reviewed_by: ""
---

Phương trình trạng thái ở @sec:gas-laws còn để lại một câu hỏi: với một chất khí cho trước, hằng số $pV/T$ bằng bao nhiêu? Một phần câu trả lời thì dễ. Giữ nguyên áp suất và nhiệt độ mà lấy gấp đôi lượng khí thì thể tích cũng gấp đôi. Vậy hằng số này tỉ lệ với lượng khí. Phần còn lại thì bất ngờ hơn: nếu đếm lượng khí theo mol, hằng số ấy như nhau với mọi chất khí.

## Lượng chất

Muốn đếm lượng khí thì phải đếm phân tử, mà phân tử thì nhiều vô kể: mỗi hơi thở đã có chừng $10^{22}$ phân tử. Vì thế vật lí và hóa học đếm chúng theo một đơn vị lớn. **Lượng chất** $n$ của một mẫu là số hạt $N$ trong mẫu, đếm theo mol:
$$ n = \frac{N}{N_\mathrm{A}} , $$ {#eq:gas-amount}
trong đó hằng số Avogadro $N_\mathrm{A} = \const{N_A}$ là giá trị chính xác. Từ năm 2019, mol được định nghĩa đúng bằng chừng ấy hạt [@bipm2019], cũng như hằng số Boltzmann được ấn định để định nghĩa kelvin. Khi đếm phải nói rõ hạt gì, vì mỗi mol phân tử ôxi chứa hai mol nguyên tử ôxi.

Một mol nặng bao nhiêu? Khối lượng ấy gọi là khối lượng mol $M$. Nitơ, $\mathrm{N_2}$, có khối lượng mol \qty{28.01}{g/mol}, nên mỗi phân tử nitơ nặng
$$ m = \frac{M}{N_\mathrm{A}} = \frac{\qty{0.02801}{kg/mol}}{\qty{6.022e23}{mol^{-1}}} = \qty{4.65e-26}{kg} . $$
Không khí khô là hỗn hợp, tính theo số phân tử thì có khoảng 78 % nitơ, 21 % ôxi và 1 % argon. Khối lượng mol trung bình của không khí là \qty{28.96}{g/mol}. Mẫu có khối lượng $m_\text{s}$ thì có $n = m_\text{s}/M$ mol.

## Định luật Avogadro và thể tích mol

Vì sao mol của mọi chất khí lại giống nhau? Gợi ý đầu tiên đến từ hóa học. Năm 1811, Amedeo Avogadro đọc các kết quả của Gay-Lussac về thể tích những chất khí phản ứng với nhau [@avogadro1811]. Ở cùng áp suất và nhiệt độ, hai thể tích hiđrô với một thể tích ôxi cho hai thể tích hơi nước. Các thể tích luôn theo những tỉ lệ số nguyên nhỏ. Avogadro đưa ra lời giải thích: ở cùng áp suất và nhiệt độ, những thể tích bằng nhau của mọi chất khí chứa cùng số phân tử. Như thế, các số nguyên nhỏ kia chính là số phân tử tham gia phản ứng. Phải năm mươi năm sau giả thuyết này mới được chấp nhận.

Nếu Avogadro đúng thì ở cùng áp suất và nhiệt độ, mol của mọi chất khí chiếm cùng thể tích, gọi là thể tích mol. Ở \qty{0}{°C} và \qty{101.325}{kPa}, thể tích mol là \qty{22.414}{L}. Khí thực sát với con số này đến đâu? @fig:gas-molar-volume so sánh năm chất khí. Heli và hiđrô chiếm chỗ nhiều hơn 0,05 và 0,06 %, còn cacbon điôxit thì ít hơn 0,7 %. Hạ áp suất xuống thì các chênh lệch này cũng nhỏ đi theo cùng tỉ lệ.

::: figure fig:gas-molar-volume {fig=t1-02-molar-volume width=0.8}
Thể tích của một mol của năm chất khí ở \qty{0}{°C} và \qty{101.325}{kPa}, tính từ các hệ số virial thứ hai đo được của chúng [@dymond1980]. Đường nét đứt là thể tích mol của khí lí tưởng, \qty{22.414}{L}. Trục bắt đầu từ \qty{22.0}{L} để thấy rõ các chênh lệch, lớn nhất là 0,7 %.
:::

## Khí lí tưởng và định luật của nó

Giờ ta gộp ba điều trên lại. Với lượng khí cố định, $pV/T$ là hằng số. Hằng số ấy tỉ lệ với lượng khí. Và theo định luật Avogadro, nó như nhau với mol của mọi chất khí. Gọi giá trị cho một mol là $R$, thì với $n$ mol
$$ pV = nRT . $$ {#eq:gas-ideal-law}
Hằng số khí mol $R = \const{R}$ là tích $N_\mathrm{A} k_\mathrm{B}$, nên từ năm 2019 nó cũng là giá trị chính xác. Muốn đếm phân tử thay cho mol, ta thay $n = N/N_\mathrm{A}$ vào @eq:gas-ideal-law:
$$ pV = N k_\mathrm{B} T . $$ {#eq:gas-ideal-law-n}
Hóa học hay dùng dạng theo mol, còn vật lí thường dùng dạng theo số phân tử. Hai dạng là cùng một định luật.

::: definition def:gas-ideal (Khí lí tưởng)
Một **khí lí tưởng** là một chất khí có phương trình trạng thái $pV = nRT$ ở mọi trạng thái. Hệ thức $pV = nRT = N k_\mathrm{B} T$ là **định luật khí lí tưởng**.
:::

Không có khí thực nào là lí tưởng, nhưng ở áp suất thấp chất khí nào cũng gần lí tưởng. Không khí trong phòng chỉ lệch khỏi định luật này chưa đến 0,1 %. Đây cũng chính là định luật mà Chương 1 dùng cho nhiệt kế khí, và nó đúng nhất ở nơi nhiệt kế ấy tốt nhất. Vậy nó sai ở đâu? @sec:gas-mixtures sẽ trả lời.

Định luật này cho ta biết gì về không khí trong phòng? Trước hết, nó cho khối lượng riêng của chất khí. Thể tích $V$ chứa khối lượng $nM$, nên khối lượng riêng là
$$ \rho = \frac{nM}{V} = \frac{pM}{RT} . $$ {#eq:gas-density}
Với không khí khô ở \qty{20}{°C} và \qty{101.325}{kPa}, công thức cho \qty{1.204}{kg/m^3}. Định luật còn cho biết các phân tử dày đặc đến đâu. Số phân tử trong mỗi đơn vị thể tích là $N/V = p/(k_\mathrm{B}T) = \qty{2.50e25}{m^{-3}}$. Lấy nghịch đảo căn bậc ba của số này, ta được \qty{3.4}{nm}, là khoảng cách trung bình giữa các phân tử. Khoảng cách ấy gấp chừng mười lần kích thước phân tử.

::: example ex:gas-tyre (Một lốp xe vào buổi sáng có sương giá)
Lốp xe ở đầu chương chỉ \qty{220}{kPa} trên đồng hồ đo ở \qty{30}{°C}, với không khí xung quanh ở \qty{101.3}{kPa}. Tìm số chỉ của đồng hồ đo ở \qty{-5}{°C} và ở \qty{0}{°C}, nếu không có không khí nào bị rò ra và thể tích của lốp không đổi.

*Áp suất tuyệt đối.* Khí trong lốp ở $p_1 = 220 + 101{,}3 = \qty{321.3}{kPa}$ và $T_1 = \qty{303.15}{K}$. Ở $T_2 = \qty{268.15}{K}$, lượng khí và thể tích vẫn như cũ.

*Giải.* Theo @eq:gas-ideal-law, $p/T = nR/V$ không đổi, nên
$$ p_2 = p_1 \frac{T_2}{T_1} = \qty{321.3}{kPa} \times \frac{268.15}{303.15} = \qty{284.2}{kPa} . $$
Đồng hồ đo chỉ $284{,}2 - 101{,}3 = \qty{183}{kPa}$. Ở \qty{0}{°C}, $p = \qty{321.3}{kPa} \times 273{,}15/303{,}15 = \qty{289.5}{kPa}$, và đồng hồ đo chỉ \qty{188}{kPa}, không phải số không.

*Kiểm tra.* Áp suất giảm 12 %, đúng bằng mức giảm của nhiệt độ kelvin. Nếu đồng hồ đi theo nhiệt độ Celsius thì ở \qty{-5}{°C} nó đã chỉ dưới không. Khi đó áp suất trong lốp thấp hơn áp suất không khí xung quanh. Vậy đường dự đoán của bạn trên @fig:gas-predict phải về áp suất tuyệt đối bằng không tại \qty{-273}{°C}, chứ không về áp suất dư bằng không tại \qty{0}{°C}.
:::

::: example ex:gas-breath (Các phân tử trong một hơi thở)
Một hơi thở nhẹ đưa vào \qty{0.50}{L} không khí ở nhiệt độ cơ thể, \qty{37}{°C}, và \qty{101.3}{kPa}. Tìm lượng khí và số phân tử.

*Giải.* Với $T = \qty{310.15}{K}$, @eq:gas-ideal-law-n cho
$$ N = \frac{pV}{k_\mathrm{B} T} = \frac{\qty{101300}{Pa} \times \qty{5.0e-4}{m^3}}{\qty{1.381e-23}{J/K} \times \qty{310.15}{K}} = 1.18 \times 10^{22} , $$
và $n = N / N_\mathrm{A} = \qty{0.0196}{mol}$.

*Kiểm tra.* Ở \qty{0}{°C}, một mol chiếm \qty{22.4}{L}, nên nửa lít là khoảng $1/45$ mol, tức \qty{0.022}{mol}. Hơi thở ấm hơn nên cùng thể tích chứa ít hơn 12 % số phân tử, và ta được \qty{0.0196}{mol}.
:::

::: example ex:gas-everest (Không khí trên đỉnh Everest)
Trên đỉnh Everest, áp suất là \qty{33.7}{kPa} [@west1983]. Lấy nhiệt độ của không khí ở đó là \qty{-25}{°C}. Tìm khối lượng riêng của nó, và so sánh với khối lượng riêng của không khí ở mực nước biển ở \qty{20}{°C}.

*Giải.* Theo @eq:gas-density với $M = \qty{0.02896}{kg/mol}$ và $T = \qty{248.15}{K}$,
$$ \rho = \frac{\qty{33700}{Pa} \times \qty{0.02896}{kg/mol}}{\qty{8.314}{J/(mol.K)} \times \qty{248.15}{K}} = \qty{0.473}{kg/m^3} . $$
Ở mực nước biển là \qty{1.204}{kg/m^3}, nên tỉ số là 0,393.

*Kiểm tra.* Nếu chỉ tính áp suất thì tỉ số là $33{,}7/101{,}3 = 0{,}333$. Nhưng không khí lạnh đặc hơn, gấp $293{,}15/248{,}15 = 1{,}18$ lần, và $0{,}333 \times 1{,}18 = 0{,}393$. Vậy mỗi hơi thở cùng thể tích chỉ đem lại cho người leo núi 39 % lượng ôxi so với ở mực nước biển. Vì thế phần lớn người leo Everest mang bình ôxi.
:::

::: check chk:gas-ideal-law
1. Có bao nhiêu phân tử trong \qty{2.0}{mol} heli? Khối lượng của chúng là bao nhiêu, với $M = \qty{4.00}{g/mol}$?
2. Tìm thể tích của \qty{1.0}{mol} khí lí tưởng ở \qty{20}{°C} và \qty{101.3}{kPa}.
3. Hai bình có cùng thể tích, ở cùng nhiệt độ và áp suất, chứa hiđrô và cacbon điôxit. Bình nào chứa nhiều phân tử hơn? Bình nào chứa khối lượng lớn hơn?
4. Tìm khối lượng riêng của heli ở \qty{20}{°C} và \qty{101.3}{kPa}. Vì sao một quả bóng bay chứa heli bay lên?
:::
