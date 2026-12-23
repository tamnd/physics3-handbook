---
title: Bài tập
source: content/A1-astronomy/09-how-stars-die/exercises.md
source_hash: 307fa036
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

## Siêu tân tinh

::: exercise exr:die-cobalt-decay (SN 1987A mờ dần) {level=1 kind=computation}
Sau đỉnh sáng, ánh sáng của SN 1987A đến từ sự phân rã của coban 56 thành sắt 56, với chu kì bán rã 77 ngày [@arnett1989]. Vụ nổ đã tạo ra $0.07\,M_\odot$ niken 56, lượng này trở thành cùng số hạt nhân coban. Mỗi lần coban phân rã giải phóng $\qty{4.566}{MeV}$ [@wang2021]. (a) Nếu toàn bộ năng lượng phân rã thành ánh sáng, siêu tân tinh mờ đi bao nhiêu cấp sao trong 100 ngày? (b) Có bao nhiêu hạt nhân coban, và lúc đầu các phân rã cho công suất bao nhiêu? So nó với $L_\odot$. (c) Một năm và hai năm sau, công suất là bao nhiêu? (d) Sau vài năm, ánh sáng giảm xuống dưới công suất ở (c). Hãy nêu một lí do.
:::

::: exercise exr:die-ia-distance (Ta thấy được siêu tân tinh loại Ia xa đến đâu) {level=2 kind=computation}
Coi một siêu tân tinh loại Ia ở đỉnh sáng có độ trưng gấp $4 \times 10^9$ lần Mặt Trời trong dải $V$, với $M_{V,\odot} = 4.81$. (a) Tìm cấp sao tuyệt đối của nó theo @eq:dst-absolute-luminosity. (b) Mắt thường thấy được nó tới khoảng cách nào, nếu mắt thấy tới $m_V = 6$? (c) Một kính thiên văn lớn phát hiện được nó tới khoảng cách nào, nếu kính thấy tới $m_V = 24$? (d) Vì sao đáp số ở (c) chỉ là một chỉ dẫn thô? Chương 11 quay lại câu hỏi này.
:::

::: exercise exr:die-wd-program (Sao lùn trắng trên máy tính) {level=3 kind=computation}
@sec:die-white-dwarfs dùng $v = p/m_\mathrm{e}$ cho electron chậm và $v = c$ cho electron nhanh. Thuyết tương đối hẹp cho một quy tắc dùng được ở mọi tốc độ, $v = pc/\sqrt{p^2 + m_\mathrm{e}^2 c^2}$, mà ta dùng như một kết quả có sẵn. Hãy viết một chương trình ngắn nhận khối lượng $M$ và tìm bán kính $R$ tại đó áp suất $n_\mathrm{e} p v$ bằng $G M^2/R^4$, với $n_\mathrm{e} = M/(2 m_\mathrm{p} R^3)$ và $p = \hbar n_\mathrm{e}^{1/3}$. Chia đôi một khoảng của $R$ cho tới khi hai vế khớp nhau tới một phần triệu. (a) Chạy chương trình với $M$ từ 0,1 đến 0,99 lần giá trị ước lượng của @eq:die-chandrasekhar, rồi vẽ $R$ theo $M$. (b) So mỗi bán kính với @eq:die-wd-radius. Từ khối lượng nào trở lên hai giá trị chênh nhau hơn 10 phần trăm? (c) In $v/c$ cho mỗi khối lượng, và chứng tỏ rằng nó bằng $(M/M_\mathrm{Ch})^{2/3}$, với $M_\mathrm{Ch}$ là giá trị ước lượng. (d) Dùng (c) để chứng tỏ rằng $R$ bằng bán kính của @eq:die-wd-radius nhân với $\sqrt{1 - (M/M_\mathrm{Ch})^{4/3}}$. Điều gì xảy ra khi $M$ tiến tới $M_\mathrm{Ch}$? So hình dạng này với đường lí thuyết đầy đủ trong @fig:die-wd-mass-radius.
:::

::: exercise exr:die-neutrino-mass (Cân neutrino bằng SN 1987A) {level=3 kind=derivation}
Một hạt có năng lượng nghỉ $mc^2$ nhỏ hơn nhiều so với năng lượng $E$ của nó thì đi chậm hơn ánh sáng một chút. Sau thời gian bay $t$, nó tụt lại sau ánh sáng một khoảng
$$ \Delta t = \frac{t}{2} \left( \frac{mc^2}{E} \right)^2 , $$
một kết quả của thuyết tương đối hẹp mà ta dùng như có sẵn. (a) Các neutrino của SN 1987A đã bay bao lâu, từ khoảng cách $\qty{50}{kpc}$? (b) Hai neutrino xuất phát cùng lúc, một hạt 10 MeV và một hạt 30 MeV. Tìm khoảng cách giữa hai lúc chúng tới nơi nếu $mc^2 = \qty{10}{eV}$. (c) 11 sự kiện ở Kamiokande II có năng lượng từ 7,5 đến 36 MeV, và tất cả tới trong vòng 13 s [@hirata1987]. Giả sử mọi neutrino rời ngôi sao cùng một lúc. Giá trị $mc^2$ lớn nhất còn phù hợp là bao nhiêu? (d) Vì sao giới hạn ở (c) chỉ là thô?
:::

## Sao neutron và sao xung

::: exercise exr:die-ns-surface (Trên một sao neutron) {level=1 kind=computation}
Xét một sao neutron $1.4\,M_\odot$, bán kính $\qty{10}{km}$. (a) Tìm gia tốc trọng trường ở bề mặt, rồi so với $\qty{9.81}{m/s^2}$ và với Sirius B (@exr:die-sirius-b-gravity). (b) Tìm tốc độ thoát, tính theo phần của $c$. (c) Một hòn sỏi rơi một mét thì chạm bề mặt với tốc độ bao nhiêu, nếu $g$ không đổi trên mét đó?
:::

::: exercise exr:die-fastest-pulsar (Sao xung nhanh nhất) {level=2 kind=derivation}
Sao xung nhanh nhất từng biết quay 716 vòng mỗi giây [@hessels2006]. (a) Tìm tốc độ ở xích đạo của nó với bán kính $\qty{10}{km}$, tính theo phần của $c$. (b) Theo @ex:die-breakup, một ngôi sao không bị văng tung ra nếu $P \geq 2\pi\sqrt{R^3/GM}$. Chứng tỏ rằng điều này đòi hỏi khối lượng riêng trung bình $\rho \geq 3\pi/(G P^2)$, rồi tính giá trị đó cho sao xung này. So với @ex:die-ns-density. (c) Với $1.4\,M_\odot$, sao xung này có thể có bán kính lớn nhất là bao nhiêu?
:::

::: exercise exr:die-double-pulsar (Quỹ đạo của sao xung kép) {level=2 kind=computation}
Hai sao neutron của PSR J0737$-$3039 có khối lượng $1.338\,M_\odot$ và $1.249\,M_\odot$, và quay quanh nhau mỗi $\qty{8835}{s}$ [@kramer2021]. (a) Tìm bán trục lớn của quỹ đạo bằng @eq:kepler-third-law, theo mét và theo bán kính Mặt Trời. (b) Tìm tốc độ trên quỹ đạo, $2\pi a/P$, theo phần của $c$. (c) Quỹ đạo co lại chừng 7 mm mỗi ngày (@sec:die-neutron-stars). Với tốc độ đó, bao lâu thì nó co lại hết? (d) Thuyết tương đối rộng cho biết tốc độ co tăng theo $a^{-3}$, nên thời gian còn lại bằng một phần tư đáp số ở (c). So với 85 triệu năm ở @sec:die-neutron-stars.
:::

## Lỗ đen

::: exercise exr:die-tidal (Rơi vào lỗ đen) {level=2 kind=derivation}
Một người cao $h$ rơi chân trước về phía một khối lượng $M$. (a) Chứng tỏ rằng ở khoảng cách $r$, lực hút lên mỗi kilôgam ở chân lớn hơn ở đầu chừng $2GMh/r^3$, khi $h \ll r$. (b) Tính giá trị đó với $h = \qty{2}{m}$ tại chân trời của một lỗ đen $10\,M_\odot$, rồi so với $\qty{9.81}{m/s^2}$. (c) Làm tương tự tại chân trời của Sgr A*, $4 \times 10^6\,M_\odot$, và của M87*, $6.5 \times 10^9\,M_\odot$. (d) Tại chân trời nào người đó không nhận thấy gì?
:::

::: exercise exr:die-gw-power (Công suất của GW150914) {level=1 kind=computation}
GW150914 phát đi ba khối lượng Mặt Trời dưới dạng sóng [@abbott2016], phần lớn trong khoảng $\qty{0.2}{s}$. (a) Tìm năng lượng và công suất trung bình, rồi so công suất với $L_\odot$. (b) Mặt Trời phát sáng trong khoảng mười tỉ năm. Năng lượng ở (a) bằng toàn bộ ánh sáng của bao nhiêu đời Mặt Trời? (c) Độ biến dạng giảm theo $1/d$. Nếu cú hợp nhất ấy xảy ra ở $\qty{8.2}{kpc}$, khoảng cách tới tâm Ngân Hà, thay vì 410 Mpc, thì độ biến dạng và độ thay đổi chiều dài của một cánh tay 4 km là bao nhiêu?
:::

::: exercise exr:die-eht-resolution (Một kính thiên văn cỡ Trái Đất) {level=1 kind=computation}
Kính thiên văn Chân trời Sự kiện nối các chảo vô tuyến khắp Trái Đất, nên đường đáy dài nhất của nó cỡ đường kính Trái Đất, $\qty{12742}{km}$. Nó quan sát ở bước sóng $\qty{1.3}{mm}$. (a) Tìm năng suất phân giải $\lambda/B$ theo @eq:tel-interferometer, tính bằng phần triệu giây cung. (b) Vòng của M87* rộng $42 \pm 3$ phần triệu giây cung [@eht2019]. Vòng ấy gấp bao nhiêu lần năng suất phân giải? (c) Điều đó nói gì về độ sắc nét của các ảnh trong @fig:die-eht? (d) Vì sao kính không thể sắc nét hơn nhờ một đường đáy dài hơn trên mặt đất?
:::
