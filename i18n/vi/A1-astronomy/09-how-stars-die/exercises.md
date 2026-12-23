---
title: Bài tập
source: content/A1-astronomy/09-how-stars-die/exercises.md
source_hash: a6f2688f
translator: agent:m1ch08
reviewed_by: ""
---

Ghi mỗi đáp số với số chữ số có nghĩa bằng số chữ số có nghĩa của dữ liệu. Nếu bài không cho giá trị khác, với Mặt Trời lấy $L_\odot = \qty{3.828e26}{W}$, $R_\odot = \qty{6.957e8}{m}$, $M_\odot = \qty{1.988e30}{kg}$ và $T_\mathrm{eff} = \qty{5772}{K}$, cùng $\qty{1}{au} = \const{au}$, $\qty{1}{yr} = \qty{3.156e7}{s}$ và $\qty{1}{MeV} = \qty{1.602e-13}{J}$. Ở khoảng cách $d$ parsec, góc 1 giây cung trải ra $d$ đơn vị thiên văn.

## Rời dãy chính

::: exercise exr:die-agb-surface (Bề mặt của Mặt Trời khổng lồ) {level=1 kind=computation}
Trên nhánh khổng lồ tiệm cận, ngôi sao mô hình một khối lượng Mặt Trời ở @sec:die-giants đạt $R = 350\,R_\odot$ và $L = 5700\,L_\odot$. (a) Dùng @eq:str-luminosity-radius và các tỉ số với Mặt Trời, tìm nhiệt độ bề mặt của sao. (b) Thử lại cách tính ở đỉnh nhánh khổng lồ đỏ, với $R = 173\,R_\odot$ và $L = 2400\,L_\odot$. Ở đó mô hình cho $\qty{3070}{K}$. (c) Mỗi mét vuông của sao khổng lồ ở câu (a) phát ra bao nhiêu phần công suất của một mét vuông Mặt Trời?
:::

::: exercise exr:die-flash-energy (Năng lượng của chớp heli) {level=1 kind=estimation}
Trong chớp heli, lõi có thể tỏa ra khoảng $10^{11}\,L_\odot$ trong vài giây [@carroll2007]. Lấy công suất này trong $\qty{3}{s}$. (a) Chớp heli giải phóng bao nhiêu năng lượng? (b) Mặt Trời ngày nay cần bao lâu để phát ra chừng ấy năng lượng? (c) Theo @ex:die-fuel-energy, phải có bao nhiêu heli nhiệt hạch thành cacbon mới cho được năng lượng đó? So với khối lượng Trái Đất, $\qty{5.97e24}{kg}$, và với lõi $0.47\,M_\odot$. (d) Vì sao bề mặt ngôi sao không sáng lên trong lúc chớp heli?
:::

::: exercise exr:die-core-growth (Lõi lớn nhanh đến đâu) {level=2 kind=estimation}
Ở đỉnh nhánh khổng lồ đỏ, ngôi sao mô hình tỏa ra $2400\,L_\odot$, gần như toàn bộ từ lớp vỏ đốt hiđrô. Mỗi kilôgam hiđrô cho $\qty{6.4e14}{J}$ (@ex:die-fuel-energy). (a) Mỗi giây có bao nhiêu kilôgam hiđrô cháy? (b) Mỗi năm lớp vỏ đổ thêm vào lõi bao nhiêu heli, tính theo khối lượng Mặt Trời? (c) Với tốc độ này, lõi cần bao lâu để nặng thêm $0.01\,M_\odot$? (d) Mỗi kilôgam hiđrô thêm vào lõi ít hơn một kilôgam heli một chút. Vì sao?
:::

## Sao lùn trắng

::: exercise exr:die-ring-age (Hai tuổi của Tinh vân Chiếc Nhẫn) {level=2 kind=data}
Theo trục dài, vành sáng của Tinh vân Chiếc Nhẫn rộng 88 giây cung, và khí bay ra ngoài với tốc độ khoảng $\qty{19}{km/s}$ [@odell2013a]. Tinh vân cách ta 790 parsec. (a) Tìm bán kính của vành theo trục dài, bằng đơn vị thiên văn và bằng mét. (b) Với tốc độ $\qty{19}{km/s}$, khí cần bao lâu để ra tới đó? (c) Các ảnh chụp cách nhau nhiều năm cho tuổi khoảng 4000 năm [@odell2013b]. Muốn có tuổi đó, khí ở mép vành phải đi ngang qua bầu trời với tốc độ bao nhiêu? (d) Nêu hai lí do khiến tuổi ở câu (b) và câu (c) có thể khác nhau.
:::

::: exercise exr:die-sirius-b-gravity (Đứng trên Sirius B) {level=1 kind=computation}
Sirius B có $M = 1.018\,M_\odot$ và $R = \qty{5634}{km}$ [@bond2017]. (a) Tìm gia tốc trọng trường ở bề mặt sao, rồi so với $\qty{9.81}{m/s^2}$. (b) Tìm tốc độ thoát từ bề mặt, $\sqrt{2GM/R}$, và ghi nó thành một phần của tốc độ ánh sáng. (c) Ở đó, người nặng $\qty{70}{kg}$ có trọng lượng bao nhiêu niutơn?
:::

::: exercise exr:die-wd-scaling (Nặng hơn và đặc hơn) {level=2 kind=derivation}
Theo @eq:die-wd-radius, sao lùn trắng có $R \propto M^{-1/3}$. (a) Chứng tỏ thể tích tỉ lệ với $M^{-1}$ và khối lượng riêng trung bình tỉ lệ với $M^2$. (b) Với $n_\mathrm{e} = \rho/(2 m_\mathrm{p})$, chứng tỏ khoảng cách giữa các electron tỉ lệ với $M^{-2/3}$, còn tốc độ $v = \hbar n_\mathrm{e}^{1/3}/m_\mathrm{e}$ của chúng tỉ lệ với $M^{2/3}$. (c) Sirius B có $1.018\,M_\odot$, $R = \qty{5634}{km}$ và $\rho = \qty{2.70e9}{kg/m^3}$ (@ex:die-sirius-b-density). Dùng các tỉ lệ trên để suy ra cho sao lùn trắng $0.6\,M_\odot$. So bán kính tìm được với 8600 và 9100 kilômét đo được của Procyon B và 40 Eridani B. Vì sao suy từ Sirius B lại cho kết quả quá nhỏ?
:::

::: exercise exr:die-electron-speed (Electron trong Sirius B) {level=2 kind=computation}
Mỗi mét khối Sirius B chứa $n_\mathrm{e} = \qty{8.1e35}{m^{-3}}$ electron (@sec:die-white-dwarfs). (a) Tìm khoảng cách $d = n_\mathrm{e}^{-1/3}$, động lượng $p \approx \hbar/d$ và tốc độ $v = p/m_\mathrm{e}$. Tốc độ này bằng bao nhiêu phần tốc độ ánh sáng? (b) So $v$ với tốc độ do nhiệt của electron, $\sqrt{3 k_\mathrm{B} T/m_\mathrm{e}}$, ở $\qty{1e7}{K}$. Chuyển động nào quyết định áp suất? (c) Theo quy tắc này, $n_\mathrm{e}$ bằng bao nhiêu thì $v = c$? Với $n_\mathrm{e} = \rho/(2 m_\mathrm{p})$, tìm khối lượng riêng trung bình khi đó và so với Sirius B.
:::

## Sao có khối lượng lớn

::: exercise exr:die-betelgeuse-size (Kích thước của Betelgeuse) {level=1 kind=data}
Đĩa của Betelgeuse rộng 42,6 phần nghìn giây cung [@montarges2021]. Joyce và cộng sự đặt ngôi sao ở khoảng cách 168 parsec, trong khoảng từ 153 đến 195 parsec [@joyce2020]. (a) Tìm bán kính của sao bằng đơn vị thiên văn, bằng mét và bằng bán kính Mặt Trời. (b) Đặt vào chỗ Mặt Trời, nó có vươn tới quỹ đạo Sao Hỏa, ở 1,52 au, hay quỹ đạo Sao Mộc, ở 5,2 au, không? (c) Khoảng sai lệch của khoảng cách làm bán kính thay đổi thế nào? (d) Giả sử Betelgeuse có độ trưng bằng mô hình ở @sec:die-massive-stars, $85\,000\,L_\odot$. Khi đó nhiệt độ bề mặt là bao nhiêu?
:::

::: exercise exr:die-stage-energy (Năng lượng của từng bước) {level=2 kind=computation}
Năng lượng liên kết trên mỗi nucleon là 7,07 MeV với heli 4 và 7,68 MeV với cacbon 12. Với ôxi 16 nó là 7,98 MeV, với sắt 56 là 8,79 MeV [@wang2021]. Lấy khối lượng một nucleon là $\qty{1.661e-27}{kg}$. (a) Xét ba bước: heli 4 thành cacbon 12, cacbon 12 thành ôxi 16, và ôxi 16 thành sắt 56. Tìm năng lượng của mỗi bước, trên mỗi nucleon và trên mỗi kilôgam. (b) So mỗi giá trị với $\qty{6.4e14}{J/kg}$ của hiđrô. (c) Bước đầu tiên cho bao nhiêu phần năng lượng của cả chặng từ heli đến sắt? (d) Con số 7,07 MeV gợi ý rằng hiđrô nhiệt hạch thành heli cho 7,07 MeV trên mỗi nucleon. Khối lượng các nguyên tử lại cho $\qty{26.73}{MeV}$ với bốn nguyên tử hiđrô, tức 6,68 MeV trên mỗi nucleon. Neutron nặng hơn nguyên tử hiđrô 0,78 MeV. Hãy giải thích chỗ chênh lệch.
:::

::: exercise exr:die-chandrasekhar-iron (Giới hạn của lõi sắt) {level=3 kind=derivation}
@eq:die-chandrasekhar giả thiết mỗi electron đi với hai nucleon. Gọi $\mu_\mathrm{e}$ là số nucleon ứng với mỗi electron, để $n_\mathrm{e} = \rho/(\mu_\mathrm{e} m_\mathrm{p})$. (a) Làm lại phép ước lượng và chứng tỏ khối lượng lớn nhất tỉ lệ với $\mu_\mathrm{e}^{-2}$. (b) Tìm $\mu_\mathrm{e}$ của sắt 56, có 26 proton. Tìm giới hạn cho sắt theo phép ước lượng, và theo tỉ lệ từ giá trị đầy đủ $1.44\,M_\odot$ của cacbon và ôxi. (c) @sec:die-massive-stars cho lõi sắt khoảng $1.4\,M_\odot$ trước khi sụp đổ, lớn hơn giá trị ở câu (b). Nêu một điều mà lí thuyết lạnh bỏ qua, nhờ đó lõi đỡ được nhiều hơn.
:::
