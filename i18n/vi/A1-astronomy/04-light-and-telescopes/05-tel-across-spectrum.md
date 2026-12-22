---
title: Kính thiên văn trên khắp phổ
source: content/A1-astronomy/04-light-and-telescopes/05-tel-across-spectrum.md
source_hash: "e8e5f3ea"
translator: agent:m1ch12
reviewed_by: ""
---

Ánh sáng là một dải của một phổ rộng, @sec:emw-spectrum. Các ngôi sao, chất khí và các thiên hà còn phát ra tia gamma, tia X, tử ngoại, hồng ngoại và sóng vô tuyến, và mỗi dải cho thấy những điều mà các dải khác bỏ lỡ. Nhưng dải nào tới được mặt đất, và dải nào cần một kính thiên văn ở trên không khí? Để trả lời, ta tìm xem tia X đi vào không khí được bao xa từ khối lượng không khí phía trên mỗi độ cao. Rồi ta đặt các kính thiên văn lớn ngày nay trên một trục bước sóng.

## Các cửa sổ của không khí

Không khí chặn phần lớn ánh sáng từ không gian, nhưng không chặn hết. Một **cửa sổ khí quyển** là một dải bước sóng mà không khí cho đi qua tới mặt đất, và có hai cửa sổ rộng, @fig:tel-atmos-opacity. Cửa sổ quang học trải từ khoảng $\qty{300}{nm}$ đến $\qty{1}{\mu m}$, và cửa sổ vô tuyến từ khoảng $\qty{1}{cm}$ đến khoảng $\qty{20}{m}$ [@fraknoi2022, Section 5.2]. Ở phía ngắn của cửa sổ quang học, ôzôn, ôxi và nitơ hấp thụ tử ngoại, tia X và tia gamma. Trong vùng hồng ngoại, hơi nước và cacbon điôxit hấp thụ phần lớn ánh sáng, nhưng vài cửa sổ hẹp vẫn mở. Các sóng dài hơn khoảng $\qty{20}{m}$ bị tầng điện li, lớp khí mang điện ở cao trên mặt đất, đẩy ngược trở lại. @fig:emw-windows cho thấy cùng các cửa sổ đó trên toàn bộ phổ.

::: figure fig:tel-atmos-opacity {fig=a1-04-atmos-opacity width=1}
Phần ánh sáng từ không gian bị không khí chặn lại trước khi tới mặt đất, theo bước sóng. Không khí trong suốt ở cửa sổ quang học, từ $\qty{300}{nm}$ đến $\qty{1}{\mu m}$, và ở cửa sổ vô tuyến, từ $\qty{1}{cm}$ đến $\qty{20}{m}$. Ôzôn, ôxi và nitơ chặn các sóng ngắn, hơi nước và cacbon điôxit chặn phần lớn hồng ngoại, và tầng điện li chặn các sóng vô tuyến dài. Sơ đồ, theo [@fraknoi2022, Figure 5.6].
:::

Vậy một kính thiên văn trên mặt đất có thể làm việc trong hai dải và trong các cửa sổ hẹp của hồng ngoại. Với mọi dải khác, nó phải lên cao hơn phần lớn không khí, trên một ngọn núi, một khí cầu hay một tên lửa, hoặc đi vào không gian.

## Tia X đi vào không khí được bao xa

Một photon tia X đi vào không khí gặp các nguyên tử trên đường đi xuống. Mỗi nguyên tử có một khả năng nhỏ hấp thụ nó hoặc tán xạ nó ra khỏi chùm tia. Điều quan trọng là số nguyên tử trên đường đi, và do đó khối lượng không khí mà photon đi qua. Gọi $\Sigma$ là khối lượng không khí phía trên một mét vuông ở một độ cao cho trước, *cột không khí* phía trên độ cao đó.

::: derivation der:tel-air-column (Cột không khí và sự mất đi của tia X)
Không khí đứng yên đỡ trọng lượng của chính nó. Xét một cột không khí có tiết diện $A$ phía trên một độ cao cho trước. Áp suất $p$ ở độ cao đó đẩy lên đáy cột với lực $pA$. Không có gì đẩy xuống đỉnh cột, nơi không khí hết. Vậy $pA$ bằng trọng lượng của cột, $\Sigma A g$, và
$$ \Sigma = \frac{p}{g} . $$ {#eq:tel-air-column}
Ở đây $g$ được coi là như nhau ở mọi độ cao; ở $\qty{30}{km}$ nó nhỏ hơn 1 phần trăm. Bây giờ cho $N$ photon cùng một năng lượng đi thẳng xuống. Xét một lớp mỏng chứa khối lượng $\mathrm{d}\Sigma$ trên mỗi mét vuông. Trong lớp đó, mỗi photon có cùng một khả năng nhỏ $\kappa\,\mathrm{d}\Sigma$ bị đưa ra khỏi chùm tia. *Hệ số suy giảm khối lượng* $\kappa$ phụ thuộc vào năng lượng của photon và loại nguyên tử. Vậy $\mathrm{d}N = -\kappa N\,\mathrm{d}\Sigma$, và sau cột $\Sigma$ số photon còn lại là
$$ N = N_0\,e^{-\kappa\Sigma} . $$ {#eq:tel-attenuation}
Một nửa số photon còn lại sau cột $\Sigma_{1/2} = \ln 2/\kappa$.
:::

Ở mực nước biển áp suất là $p = \const{atm}$ và $g = \const{g}$, nên @eq:tel-air-column cho một cột $\qty{10329}{kg/m^2}$. Đó là mười tấn không khí đè lên mỗi mét vuông mặt đất. Áp suất ở mỗi độ cao lấy từ Khí quyển Chuẩn của Hoa Kì [@ussa1976]. Không khí phía trên $\qty{11}{km}$, độ cao của một máy bay chở khách, là $\qty{2314}{kg/m^2}$. Không khí phía trên $\qty{40}{km}$ chỉ là $\qty{29.3}{kg/m^2}$, 0,28 phần trăm của cột ở mặt đất.

::: example ex:tel-xray-half (Nơi còn lại một nửa số tia X)
Với các photon $\qty{10}{keV}$, hệ số suy giảm khối lượng của không khí là $\kappa = \qty{5.120}{cm^2/g}$, tức là $\qty{0.5120}{m^2/kg}$ [@hubbell2004]. Ở độ cao nào còn lại một nửa số photon này từ không gian? Phần nào tới được mặt đất?

Theo @eq:tel-attenuation một nửa còn lại sau cột
$$ \Sigma_{1/2} = \frac{\ln 2}{\kappa} = \frac{0.6931}{\qty{0.5120}{m^2/kg}} = \qty{1.354}{kg/m^2} . $$
Theo @eq:tel-air-column áp suất ở đó là $p = g\Sigma_{1/2} = \qty{13.28}{Pa}$, bằng một phần 7630 áp suất ở mực nước biển. Khí quyển Chuẩn đặt áp suất này ở $\qty{63.6}{km}$. Ở mặt đất $\kappa\Sigma = 0{,}5120 \times 10329 = 5288$, và phần còn lại là $e^{-5288} = 10^{-2297}$. Không một photon $\qty{10}{keV}$ nào từ không gian tới được mặt đất.
:::

Cùng các bước đó cho mỗi năng lượng của bảng cho ta @fig:tel-xray-depth. Một nửa số photon đã mất ở $\qty{85}{km}$ với $\qty{3}{keV}$, ở $\qty{43}{km}$ với $\qty{30}{keV}$ và ở $\qty{37}{km}$ với $\qty{100}{keV}$. Trên $\qty{1}{MeV}$ các photon đi xa hơn, nhưng ở $\qty{20}{MeV}$ một nửa vẫn mất ở $\qty{22}{km}$. Không dải tia X hay tia gamma nào tới được một máy bay chở khách. Vì vậy các kính thiên văn tia X bay trên tên lửa và vệ tinh, và các photon trên vài chục keV cũng có thể được bắt từ khí cầu ở $\qty{40}{km}$.

::: figure fig:tel-xray-depth {fig=a1-04-xray-depth width=0.8}
Tia X và tia gamma đi vào không khí được bao xa. (a) Cột không khí $\Sigma$ phía trên mỗi độ cao, từ @eq:tel-air-column và Khí quyển Chuẩn của Hoa Kì [@ussa1976]. (b) Độ cao tại đó còn lại một nửa số photon đi thẳng xuống, từ @eq:tel-attenuation và các hệ số suy giảm của không khí [@hubbell2004]. Các đường chấm đánh dấu một máy bay chở khách ở $\qty{11}{km}$ và một khí cầu ở $\qty{40}{km}$.
:::

## Sóng vô tuyến và hồng ngoại

Cửa sổ vô tuyến là cửa sổ rộng nhất, và các kính thiên văn vô tuyến trên mặt đất làm việc trên toàn bộ cửa sổ đó. Sóng vô tuyến dài, và theo @eq:tel-rayleigh một chảo phân giải góc tỉ lệ với bước sóng chia cho bề rộng của nó. Vì vậy các chảo vô tuyến được xây rất lớn. FAST, chảo đơn lớn nhất, rộng $\qty{500}{m}$ và lấp đầy một thung lũng cacxtơ ở Quý Châu, Trung Quốc. Nó làm việc từ $\qty{70}{MHz}$ đến $\qty{3}{GHz}$ và được hoàn thành vào tháng 9 năm 2016 [@nan2011; @jiang2019].

::: example ex:tel-fast-hubble (FAST và Hubble)
FAST quan sát vạch vô tuyến của hiđrô ở $\lambda = \qty{21}{cm}$. Hubble quan sát ánh sáng nhìn thấy $\qty{500}{nm}$ với một gương rộng $\qty{2.4}{m}$. Hãy so sánh các góc nhỏ nhất mà hai kính phân giải được.

Theo @eq:tel-rayleigh, FAST với toàn bộ bề rộng của nó phân giải được
$$ \theta = 1.22\,\frac{\qty{0.21}{m}}{\qty{500}{m}} = \qty{5.12e-4}{rad} = \qty{1.76}{′} , $$
còn Hubble phân giải được $1{,}22 \times \qty{500e-9}{m}/\qty{2.4}{m} = \qty{2.54e-7}{rad} = \qty{0.052}{″}$. Chảo rộng gấp 208 lần gương, nhưng bước sóng dài gấp 420 000 lần. Vì vậy FAST thấy kém chi tiết hơn 2000 lần. Để bằng Hubble ở $\qty{21}{cm}$, một chảo phải rộng $\qty{1008}{km}$. Thực ra mỗi lúc FAST chỉ dùng một phần rộng $\qty{300}{m}$ của chảo, và búp sóng của nó là $\qty{2.9}{′}$ [@nan2011, Table 1].
:::

@fig:tel-resolution-bands so sánh các kính thiên văn của mục này theo cùng cách đó. Nhưng các nhà thiên văn vô tuyến vượt qua giới hạn của một chảo bằng cách nối nhiều chảo. ALMA, trên cao nguyên Chajnantor ở Chile ở độ cao $\qty{5000}{m}$, nối 66 chảo $\qty{12}{m}$ và $\qty{7}{m}$ cho các bước sóng từ $\qty{0.3}{mm}$ đến $\qty{10}{mm}$ [@wootten2009]. Các chảo có thể đặt cách nhau tới $\qty{16}{km}$ [@eso2013], và khi đó hệ phân giải góc như một chảo rộng $\qty{16}{km}$: $\qty{0.016}{″}$ ở $\qty{1}{mm}$. Ở độ cao đó, phần lớn hơi nước, thứ hấp thụ các sóng vô tuyến ngắn, nằm dưới các chảo.

::: figure fig:tel-resolution-bands {fig=a1-04-resolution-bands width=0.8}
Góc nhỏ nhất mà một kính thiên văn phân giải được, từ @eq:tel-rayleigh, theo bước sóng, với các khẩu độ $\qty{2.4}{m}$, $\qty{500}{m}$ và $\qty{16}{km}$. Các điểm là Hubble ở $\qty{500}{nm}$, JWST ở $\qty{2}{\mu m}$, Herschel ở $\qty{250}{\mu m}$, ALMA ở $\qty{1}{mm}$ với các chảo cách nhau $\qty{16}{km}$ và FAST ở $\qty{21}{cm}$. FAST rộng gấp 208 lần Hubble nhưng thấy kém chi tiết hơn 2000 lần, @ex:tel-fast-hubble.
:::

Hồng ngoại có thêm một vấn đề thứ hai. Theo định luật Wien, một vật ở $\qty{300}{K}$ phát sáng mạnh nhất ở $\const{b}/\qty{300}{K} = \qty{9.66}{\mu m}$. Không khí, mái vòm và chính kính thiên văn có nhiệt độ khoảng như vậy. Vì vậy trong hồng ngoại chúng sáng như một ngọn đèn bên cạnh các nguồn mờ. Các kính thiên văn hồng ngoại được làm lạnh, và các kính tốt nhất đi vào không gian. Herschel, với một gương rộng $\qty{3.5}{m}$, được phóng năm 2009 để làm việc từ $\qty{55}{\mu m}$ đến $\qty{671}{\mu m}$ [@pilbratt2010]. JWST, với một gương rộng $\qty{6.5}{m}$, được phóng ngày 25 tháng 12 năm 2021 và làm việc từ $\qty{0.6}{\mu m}$ đến $\qty{28}{\mu m}$ [@gardner2023]. Cả hai quay quanh điểm L2, cách Trái Đất $\qty{1.5e6}{km}$ về phía không có Mặt Trời. Ở đó Mặt Trời, Trái Đất và Mặt Trăng đều nằm về một phía, và một tấm chắn giữ kính thiên văn trong bóng râm và lạnh.

## Ánh sáng nhìn thấy và tử ngoại

Trong cửa sổ quang học, mặt đất vẫn phục vụ tốt. Đài quan sát Vera C. Rubin, trên Cerro Pachón ở Chile, có một gương rộng $\qty{8.4}{m}$ và cho thấy những ảnh đầu tiên vào ngày 23 tháng 6 năm 2025 [@noirlab2025]. Máy ảnh của nó phủ từ $\qty{320}{nm}$ đến $\qty{1050}{nm}$, toàn bộ cửa sổ quang học [@ivezic2019]. Nhưng có hai điều vẫn giới hạn một kính thiên văn trên mặt đất. Không khí chuyển động làm nhòe ảnh của các ngôi sao, như @sec:tel-resolution cho thấy. Và ôzôn chặn mọi tia tử ngoại dưới $\qty{300}{nm}$.

Kính thiên văn không gian Hubble, phóng vào tháng 4 năm 1990 với một gương rộng $\qty{2.4}{m}$, tránh được cả hai [@fraknoi2022, Section 6.5]. Nó quay quanh ở độ cao $\qty{483}{km}$ trên mặt đất và làm việc từ $\qty{115}{nm}$ trong tử ngoại đến $\qty{2.5}{\mu m}$ trong hồng ngoại gần [@nasahubble2026]. Trên không khí các ngôi sao không nhấp nháy, và Hubble đạt tới giới hạn của @eq:tel-rayleigh, $\qty{0.05}{″}$ ở $\qty{500}{nm}$. Rubin, với một gương rộng gấp 3,5 lần, có thể phân giải $\qty{0.015}{″}$, nhưng không khí làm nhòe ảnh của nó tới hơn mười lần như thế.

## Tia X và tia gamma

Sóng ngắn mang nhiều năng lượng trong mỗi photon. Một photon có bước sóng $\lambda$ có năng lượng $E = hc/\lambda$, trong đó $h$ là hằng số Planck, \const{h}. Với $hc = \qty{1.2398}{keV} \times \qty{1}{nm}$, một photon $\qty{1}{nm}$ mang $\qty{1.24}{keV}$, và các nhà thiên văn tia X cho năng lượng chứ không cho bước sóng. Các photon như vậy đi xuyên vào một gương thường hoặc bị nó hấp thụ, và chúng chỉ phản xạ khi sượt qua bề mặt dưới một góc nhỏ. Vì vậy Đài quan sát tia X Chandra, phóng ngày 23 tháng 7 năm 1999, hội tụ chúng bằng bốn cặp gương lồng vào nhau, gần như song song với chùm tia [@weisskopf2002]. Nó làm việc từ $\qty{0.08}{keV}$ đến $\qty{10}{keV}$, tức là từ khoảng $\qty{15}{nm}$ đến $\qty{0.12}{nm}$, trên một quỹ đạo xa Trái Đất tới $\qty{140000}{km}$.

Tia gamma hoàn toàn không hội tụ được. Kính thiên văn Diện tích Lớn của vệ tinh Fermi, phóng năm 2008 lên một quỹ đạo cao $\qty{565}{km}$, làm việc từ $\qty{20}{MeV}$ đến hơn $\qty{300}{GeV}$ [@atwood2009]. Thay cho gương, nó có các lá vonfram mỏng, trong đó mỗi tia gamma biến thành một êlectron và một pôzitron. Vết của hai hạt cho biết tia gamma đến từ đâu, và năng lượng của chúng cho biết năng lượng của nó. Một tia gamma năng lượng cao đập vào không khí cũng gây ra một trận mưa hạt. Ánh sáng của trận mưa đó có thể được bắt từ mặt đất [@fraknoi2022, Section 6.5].

## Mọi kính thiên văn trên một trục

@fig:tel-telescopes-spectrum đặt các kính thiên văn của mục này trên một trục bước sóng. Các kính thiên văn trên mặt đất đều nằm trong các cửa sổ của @fig:tel-atmos-opacity. Rubin ở trong cửa sổ quang học, ALMA trong các cửa sổ của sóng milimét và FAST trong cửa sổ vô tuyến. Các kính thiên văn trong không gian phủ phần còn lại, từ tia gamma của Fermi tới hồng ngoại xa của Herschel. Hubble và JWST chồng lấn một phần với mặt đất, nhưng ở trên không khí chúng có được ảnh sắc nét và bầu trời tối.

::: figure fig:tel-telescopes-spectrum {fig=a1-04-telescopes-spectrum width=1}
Các kính thiên văn lớn ngày nay trên một trục bước sóng, mỗi kính được vẽ thành một thanh trên dải mà nó quan sát. Mỗi kính được ghi khẩu độ, năm bắt đầu làm việc và quỹ đạo hoặc địa điểm của nó. Các cột tô màu là các cửa sổ của không khí, trong suốt (đậm) và trong một phần (nhạt). Các kính thiên văn trên mặt đất đều đứng trong một cửa sổ. Dữ liệu từ [@atwood2009; @weisskopf2002; @nasahubble2026; @gardner2023; @pilbratt2010; @ivezic2019; @noirlab2025; @wootten2009; @eso2013; @nan2011; @jiang2019].
:::

::: check chk:tel-across-spectrum
1. Một kính thiên văn ở mực nước biển có thể quan sát những dải nào, và những dải nào cần một kính thiên văn ở trên không khí?
2. ALMA đứng ở độ cao $\qty{5000}{m}$, nơi áp suất là $\qty{54.0}{kPa}$. Phần nào của cột không khí nằm phía trên nó?
3. Vì sao một kính thiên văn hồng ngoại phải được làm lạnh, còn một kính thiên văn quang học thì không cần?
:::
