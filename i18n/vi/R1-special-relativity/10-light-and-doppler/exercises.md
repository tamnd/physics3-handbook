---
title: Bài tập
source: content/R1-special-relativity/10-light-and-doppler/exercises.md
source_hash: "0342d0d5"
translator: agent
reviewed_by: ""
---

## Hệ số Doppler

::: exercise exr:dop-radar {level=1 kind=computation}
Một súng radar phát vi sóng \qty{24.15}{GHz} về phía một ô tô đang tiến lại gần với tốc độ \qty{30}{m/s}. Ô tô phản xạ vi sóng trở lại súng. (a) Chứng tỏ rằng sóng phản xạ quay về với tần số $D^2 f$, trong đó $D$ là hệ số của @eq:dop-factor. (b) Tìm độ dịch tần số của sóng phản xạ. (c) Phần của độ dịch là bậc hai theo $\beta$ lớn bao nhiêu?
:::

::: exercise exr:dop-relay {level=2 kind=derivation}
Một nguồn, một con tàu chuyển tiếp và một máy thu nằm trên một đường thẳng. Tàu chuyển tiếp rời xa nguồn với tốc độ $0{,}5c$, và máy thu rời xa tàu chuyển tiếp với tốc độ $0{,}5c$, cả hai theo cùng một chiều. Tàu chuyển tiếp nhận ánh sáng của nguồn và phát tiếp ánh sáng có đúng tần số mà nó nhận được. (a) Tìm hệ số từ nguồn tới tàu chuyển tiếp, từ tàu chuyển tiếp tới máy thu, và tích của chúng. (b) Tìm tốc độ của máy thu đối với nguồn bằng @eq:lrt-add, và hệ số của @eq:dop-factor ở tốc độ đó. (c) Giải thích sự trùng khớp này bằng các độ nhanh của @eq:lrt-rapidity-sum.
:::

::: exercise exr:dop-second-order {level=2 kind=computation}
Ở $\beta = 0{,}01$, hãy tính tới tám chữ số thập phân hệ số của ánh sáng, @eq:dop-factor, và các hệ số của âm thanh $1/(1 - \beta)$ và $1 + \beta$, với $\beta$ là tốc độ chia cho tốc độ âm thanh. Chứng tỏ rằng hiệu giữa chúng gần bằng các số hạng bậc hai trong @eq:dop-series.
:::

## Ở mọi góc

::: exercise exr:dop-five-angles {level=1 kind=computation}
Một nguồn ở $0{,}5c$ phát ánh sáng \qty{500}{nm} trong hệ quy chiếu của nó. Hãy tìm bước sóng mà một máy thu đứng yên nhận được ở $\theta = 0$, $60°$, $90°$, $120°$ và $180°$, với $\theta$ đo trong hệ quy chiếu của máy thu. Bước sóng nào trong số đó nằm trong vùng nhìn thấy, từ khoảng \qty{380}{nm} tới \qty{750}{nm}?
:::

::: exercise exr:dop-no-shift-limits {level=2 kind=derivation}
(a) Từ @eq:dop-no-shift, chứng tỏ rằng góc không có dịch chuyển tiến tới $90°$ khi $\beta \to 0$, và tiến tới $0$ khi $\beta \to 1$. (b) Ở tốc độ nào thì góc không có dịch chuyển bằng $45°$? (c) Tìm góc không có dịch chuyển ở $0{,}99c$ và ở $0{,}999c$.
:::

::: exercise exr:dop-two-formulas {level=3 kind=derivation}
@eq:dop-angle cho tần số của một photon từ góc $\theta$ của nó trong hệ quy chiếu của máy thu, còn @eq:dop-angle-source cho tần số đó từ góc $\theta'$ của nó trong hệ quy chiếu của nguồn. Chứng tỏ rằng hai công thức cho cùng một tần số với mọi photon. (a) Chứng tỏ rằng $1 - \beta\cos\theta = 1/(\gamma^2(1 + \beta\cos\theta'))$, với $\cos\theta$ lấy từ @eq:dop-aberration. (b) Dùng (a) để chứng tỏ rằng hai công thức trùng nhau. (c) Kiểm tra kết quả với tia có $\theta = 90°$.
:::

## Quang sai

::: exercise exr:dop-headlight-electron {level=1 kind=computation}
Một electron có năng lượng \qty{1}{GeV}. Hãy tìm nửa góc của hình nón đèn pha của nó, tính bằng miliradian và bằng độ. Năng lượng nghỉ của electron là \qty{0.511}{MeV}.
:::

::: exercise exr:dop-ship-star {level=2 kind=computation}
Một con tàu chuyển động với tốc độ $0{,}5c$ qua một trường sao đứng yên. Trong hệ quy chiếu của các ngôi sao, một ngôi sao nằm ở $90°$ so với chuyển động. (a) Phi hành đoàn thấy ngôi sao ở góc nào so với hướng chuyển động? (b) Đối với phi hành đoàn, ánh sáng của nó bị dịch đi theo hệ số nào? (c) Những ngôi sao nằm phía sau con tàu trong hệ quy chiếu của các ngôi sao thì nằm ở đâu trên bầu trời của phi hành đoàn?
:::

::: exercise exr:dop-cone-energy {level=3 kind=computation}
Một nguồn chuyển động với $\gamma = 10$ và phát ánh sáng đều theo mọi hướng trong hệ quy chiếu của nó. (a) Tìm $\beta$ và nửa góc của hình nón đèn pha. (b) Tìm năng lượng của một photon trong phòng thí nghiệm, tính theo đơn vị năng lượng của nó trong hệ quy chiếu của nguồn, với $\theta' = 0$, $90°$ và $180°$. (c) Có một tia giữ nguyên năng lượng. Tìm góc của nó trong hệ quy chiếu của nguồn và trong phòng thí nghiệm, rồi so sánh góc thứ hai với @eq:dop-no-shift.
:::
