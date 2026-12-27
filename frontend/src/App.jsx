
import { useState, useRef } from "react";
import {
  BrainCircuit,
  Menu,
  X,
  ArrowRight,
  ArrowUpRight,
  Sparkles,
  FileSearch,
  ChartNoAxesCombined,
  BriefcaseBusiness,
  GraduationCap,
  ShieldCheck,
  Zap,
  CheckCircle2,
  UploadCloud,
  Target,
  FileText,
  Download,
  LoaderCircle,
} from "lucide-react";

import "./App.css";

// Deployed Render backend
const API_BASE_URL = "https://hiresense-ai-60xp.onrender.com";

function App() {
  const [menuOpen, setMenuOpen] = useState(false);
  const [selectedFile, setSelectedFile] = useState(null);
  const [uploadError, setUploadError] = useState("");
  const [jobDescription, setJobDescription] = useState("");
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [analysisData, setAnalysisData] = useState(null);
  const [analysisError, setAnalysisError] = useState("");
  const [isDownloading, setIsDownloading] = useState(false);

  const fileInputRef = useRef(null);

  const closeMenu = () => setMenuOpen(false);

  // Select and validate PDF
  const handleFileChange = (event) => {
    const file = event.target.files?.[0];

    if (!file) return;

    setAnalysisData(null);
    setAnalysisError("");
    setUploadError("");

    if (
      file.type !== "application/pdf" &&
      !file.name.toLowerCase().endsWith(".pdf")
    ) {
      setUploadError("Please upload a PDF resume only.");
      setSelectedFile(null);
      event.target.value = "";
      return;
    }

    if (file.size > 10 * 1024 * 1024) {
      setUploadError("File size must be less than 10 MB.");
      setSelectedFile(null);
      event.target.value = "";
      return;
    }

    setSelectedFile(file);
  };

  const openFilePicker = () => {
    setUploadError("");
    fileInputRef.current?.click();
  };

  // Send resume to deployed FastAPI backend
  const handleAnalyze = async () => {
    if (!selectedFile) {
      setAnalysisError("Please select a PDF resume first.");
      return;
    }

    setIsAnalyzing(true);
    setAnalysisError("");
    setAnalysisData(null);

    try {
      const formData = new FormData();

      formData.append("file", selectedFile);
      formData.append("job_description", jobDescription);
      formData.append("category", "All Industries");

      const response = await fetch(
        `${API_BASE_URL}/analyze`,
        {
          method: "POST",
          body: formData,
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Resume analysis failed.");
      }

      setAnalysisData(data);

    } catch (error) {
      setAnalysisError(
        error.message || "Unable to connect to the backend."
      );
    } finally {
      setIsAnalyzing(false);
    }
  };

  // Download generated PDF report
  const handleDownloadReport = async () => {
    if (!analysisData) return;

    setIsDownloading(true);
    setAnalysisError("");

    try {
      const response = await fetch(
        `${API_BASE_URL}/download-report`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            filename: analysisData.filename,
            analysis: analysisData.analysis,
            recommendations: analysisData.recommendations,
            learning: analysisData.learning,
          }),
        }
      );

      if (!response.ok) {
        const error = await response.json();
        throw new Error(error.detail || "Report download failed.");
      }

      const blob = await response.blob();
      const url = window.URL.createObjectURL(blob);

      const link = document.createElement("a");
      link.href = url;
      link.download = "HireSense_Resume_Report.pdf";

      document.body.appendChild(link);
      link.click();
      link.remove();

      window.URL.revokeObjectURL(url);

    } catch (error) {
      setAnalysisError(error.message);
    } finally {
      setIsDownloading(false);
    }
  };

  const features = [
    {
      icon: FileSearch,
      title: "Smart Resume Analysis",
      description:
        "Upload your resume and let AI understand your experience, education and technical skills.",
      number: "01",
    },
    {
      icon: Target,
      title: "Intelligent Skill Matching",
      description:
        "Discover your strengths, identify missing skills and understand how well you match a role.",
      number: "02",
    },
    {
      icon: BriefcaseBusiness,
      title: "Career Recommendations",
      description:
        "Explore suitable career paths based on your skills, qualifications and interests.",
      number: "03",
    },
    {
      icon: GraduationCap,
      title: "Personalized Learning",
      description:
        "Find the skills you need to improve and get guidance for your professional growth.",
      number: "04",
    },
    {
      icon: ChartNoAxesCombined,
      title: "Detailed Insights",
      description:
        "Understand your resume through clear visual insights, match scores and skill reports.",
      number: "05",
    },
    {
      icon: ShieldCheck,
      title: "Downloadable Reports",
      description:
        "Keep your resume analysis organized with downloadable PDF reports.",
      number: "06",
    },
  ];

  const steps = [
    {
      number: "01",
      title: "Upload your resume",
      description: "Upload your resume in PDF format to begin your analysis.",
      icon: UploadCloud,
    },
    {
      number: "02",
      title: "Let AI analyze",
      description: "Our intelligent system extracts and evaluates your skills.",
      icon: BrainCircuit,
    },
    {
      number: "03",
      title: "Discover your future",
      description: "Explore career matches and understand your next steps.",
      icon: Sparkles,
    },
  ];

  return (
    <div className="app-shell">

      {/* NAVIGATION */}

      <header className="navbar">
        <a href="#home" className="brand" onClick={closeMenu}>
          <span className="brand-icon">
            <BrainCircuit size={25} />
          </span>

          <span>
            HireSense<span className="brand-highlight"> AI</span>
            <small>YOUR CAREER, INTELLIGENTLY</small>
          </span>
        </a>

        <button
          className="mobile-menu-button"
          onClick={() => setMenuOpen(!menuOpen)}
          aria-label="Toggle navigation"
        >
          {menuOpen ? <X /> : <Menu />}
        </button>

        <nav className={`nav-links ${menuOpen ? "nav-open" : ""}`}>
          <a href="#home" onClick={closeMenu}>Home</a>
          <a href="#features" onClick={closeMenu}>Features</a>
          <a href="#how-it-works" onClick={closeMenu}>How It Works</a>
          <a href="#about" onClick={closeMenu}>About</a>

          <a
            href="#get-started"
            className="nav-cta"
            onClick={closeMenu}
          >
            Get Started <ArrowUpRight size={16} />
          </a>
        </nav>
      </header>

      <main>

        {/* HERO SECTION */}

        <section className="hero section-container" id="home">
          <div className="hero-content">
            <div className="eyebrow">
              <Sparkles size={15} />
              <span>YOUR AI-POWERED CAREER COMPANION</span>
            </div>

            <h1>
              Your Resume.
              <br />
              Your Potential.
              <br />
              <span className="gradient-text">Your Future.</span>
            </h1>

            <p className="hero-description">
              Discover what makes you stand out. Let intelligent resume
              analysis reveal your strengths, uncover career opportunities
              and guide your next move.
            </p>

            <div className="hero-actions">
              <button
                className="button-primary"
                onClick={openFilePicker}
              >
                Upload Your Resume <ArrowRight size={18} />
              </button>

              <a href="#features" className="button-secondary">
                Explore Features
              </a>
            </div>

            <div className="hero-trust">
              <span><CheckCircle2 size={16} /> AI-powered insights</span>
              <span><CheckCircle2 size={16} /> Easy to use</span>
              <span><CheckCircle2 size={16} /> Career focused</span>
            </div>
          </div>

          <div className="hero-visual">
            <div className="visual-glow"></div>

            <div className="floating-tag tag-top">
              <Sparkles size={15} />
              Intelligent analysis
            </div>

            <div className="dashboard-preview">
              <div className="preview-topbar">
                <div className="window-dots">
                  <i></i><i></i><i></i>
                </div>

                <span>HireSense Workspace</span>
                <span className="live-indicator">● LIVE PREVIEW</span>
              </div>

              <div className="preview-body">
                <div className="preview-heading">
                  <div>
                    <small>YOUR CAREER OVERVIEW</small>
                    <h3>Welcome back!</h3>
                    <p>Your career journey starts here.</p>
                  </div>

                  <span className="preview-avatar">
                    <BrainCircuit size={23} />
                  </span>
                </div>

                <div className="preview-stats">
                  <div className="stat-card">
                    <span>Skills identified</span>
                    <strong>12</strong>
                    <small>Across your resume</small>
                  </div>

                  <div className="stat-card">
                    <span>Career potential</span>
                    <strong className="stat-purple">Explore</strong>
                    <small>Find your best fit</small>
                  </div>
                </div>

                <div className="preview-analysis">
                  <div className="analysis-title">
                    <span>
                      <ChartNoAxesCombined size={17} />
                      Skill overview
                    </span>

                    <span className="analysis-label">ILLUSTRATIVE</span>
                  </div>

                  <div className="skill-row">
                    <span>Programming</span>
                    <div className="skill-track">
                      <div style={{ width: "85%" }}></div>
                    </div>
                  </div>

                  <div className="skill-row">
                    <span>Data Analysis</span>
                    <div className="skill-track">
                      <div style={{ width: "70%" }}></div>
                    </div>
                  </div>

                  <div className="skill-row">
                    <span>Problem Solving</span>
                    <div className="skill-track">
                      <div style={{ width: "60%" }}></div>
                    </div>
                  </div>
                </div>

                <div className="preview-footer">
                  <Sparkles size={16} />
                  Your next opportunity starts with understanding your skills.
                </div>
              </div>
            </div>

            <div className="floating-tag tag-bottom">
              <Zap size={16} />
              Smarter career decisions
            </div>
          </div>
        </section>

        {/* INTRO STRIP */}

        <section className="intro-strip">
          <div className="section-container intro-inner">
            <span>BUILT TO HELP YOU</span>
            <div>Understand your skills</div>
            <i></i>
            <div>Discover opportunities</div>
            <i></i>
            <div>Grow with confidence</div>
          </div>
        </section>

        {/* FEATURES */}

        <section className="features-section section-container" id="features">
          <div className="section-heading">
            <div className="eyebrow">
              <Sparkles size={15} />
              WHAT WE OFFER
            </div>

            <h2>
              Everything you need to
              <br />
              <span className="gradient-text">move your career forward.</span>
            </h2>

            <p>
              One intelligent platform to understand your resume,
              recognize your potential and plan your next career move.
            </p>
          </div>

          <div className="features-grid">
            {features.map((feature) => {
              const Icon = feature.icon;

              return (
                <article className="feature-card" key={feature.number}>
                  <div className="feature-card-top">
                    <span className="feature-icon">
                      <Icon size={23} />
                    </span>

                    <span className="feature-number">
                      {feature.number}
                    </span>
                  </div>

                  <h3>{feature.title}</h3>
                  <p>{feature.description}</p>

                  <a href="#get-started" className="feature-link">
                    Explore <ArrowUpRight size={16} />
                  </a>
                </article>
              );
            })}
          </div>
        </section>

        {/* HOW IT WORKS */}

        <section className="how-section" id="how-it-works">
          <div className="section-container">
            <div className="section-heading">
              <div className="eyebrow">
                <Zap size={15} />
                SIMPLE PROCESS
              </div>

              <h2>
                Three steps to a
                <br />
                <span className="gradient-text">clearer career direction.</span>
              </h2>

              <p>No complicated process. Just upload, analyze and discover.</p>
            </div>

            <div className="steps-grid">
              {steps.map((step) => {
                const Icon = step.icon;

                return (
                  <article className="step-card" key={step.number}>
                    <div className="step-number">{step.number}</div>

                    <div className="step-icon">
                      <Icon size={27} />
                    </div>

                    <h3>{step.title}</h3>
                    <p>{step.description}</p>
                  </article>
                );
              })}
            </div>
          </div>
        </section>

        {/* ABOUT */}

        <section className="about-section section-container" id="about">
          <div className="about-visual">
            <div className="about-orbit orbit-one"></div>
            <div className="about-orbit orbit-two"></div>

            <div className="about-core">
              <BrainCircuit size={65} />
              <span>HIRE SENSE AI</span>
            </div>

            <div className="orbit-label label-one">Skills</div>
            <div className="orbit-label label-two">Careers</div>
            <div className="orbit-label label-three">Growth</div>
          </div>

          <div className="about-content">
            <div className="eyebrow">
              <BrainCircuit size={15} />
              ABOUT HIRESENSE AI
            </div>

            <h2>
              Your career deserves
              <span className="gradient-text"> a smarter approach.</span>
            </h2>

            <p>
              HireSense AI is designed to make resume analysis and career
              discovery simpler. By combining intelligent text analysis
              with skill matching, it helps users better understand their
              professional strengths and opportunities.
            </p>

            <div className="about-points">
              <span><CheckCircle2 /> Understand your strengths</span>
              <span><CheckCircle2 /> Identify skill gaps</span>
              <span><CheckCircle2 /> Discover possible career paths</span>
            </div>
          </div>
        </section>

        {/* RESUME UPLOAD AND ANALYSIS */}

        <section className="cta-section section-container" id="get-started">
          <div className="cta-box">
            <div className="cta-glow"></div>

            <div className="eyebrow">
              <Sparkles size={15} />
              YOUR NEXT CHAPTER STARTS HERE
            </div>

            <h2>
              Ready to discover
              <br />
              <span className="gradient-text">your potential?</span>
            </h2>

            <p>
              Take the first step towards understanding your skills
              and exploring your career possibilities.
            </p>

            <input
              ref={fileInputRef}
              type="file"
              accept=".pdf,application/pdf"
              onChange={handleFileChange}
              style={{ display: "none" }}
            />

            <button
              className="button-primary"
              onClick={openFilePicker}
              type="button"
            >
              <UploadCloud size={18} />
              Upload Your Resume
              <ArrowRight size={18} />
            </button>

            {/* UPLOAD STATUS */}

            <div style={{ marginTop: "20px" }}>
              {uploadError && (
                <p style={{ color: "#ff7070" }}>
                  {uploadError}
                </p>
              )}

              {selectedFile && (
                <div className="selected-resume">
                  <p style={{ color: "#ffffff" }}>
                    <CheckCircle2 size={17} />
                    Resume selected successfully!
                  </p>

                  <p style={{ color: "#b8b8d0" }}>
                    <FileText size={16} />
                    {selectedFile.name}
                  </p>

                  <button
                    className="button-secondary"
                    onClick={openFilePicker}
                    type="button"
                  >
                    Change Resume
                  </button>
                </div>
              )}
            </div>

            {/* JOB DESCRIPTION */}

            {selectedFile && (
              <div style={{
                marginTop: "25px",
                width: "100%",
                maxWidth: "650px",
                marginLeft: "auto",
                marginRight: "auto",
                textAlign: "left"
              }}>
                <label style={{
                  color: "#ffffff",
                  display: "block",
                  marginBottom: "10px"
                }}>
                  Job Description
                  <span style={{ color: "#b8b8d0" }}>
                    {" "} (Optional)
                  </span>
                </label>

                <textarea
                  value={jobDescription}
                  onChange={(e) => setJobDescription(e.target.value)}
                  placeholder="Paste a job description here to calculate your resume match score..."
                  rows={5}
                  style={{
                    width: "100%",
                    padding: "14px",
                    borderRadius: "10px",
                    background: "#15152c",
                    color: "white",
                    border: "1px solid #51458c",
                    resize: "vertical",
                    fontSize: "14px",
                    boxSizing: "border-box"
                  }}
                />

                <button
                  className="button-primary"
                  type="button"
                  onClick={handleAnalyze}
                  disabled={isAnalyzing}
                  style={{
                    marginTop: "18px",
                    width: "100%",
                    justifyContent: "center",
                    opacity: isAnalyzing ? 0.7 : 1
                  }}
                >
                  {isAnalyzing ? (
                    <>
                      <LoaderCircle size={18} />
                      Analyzing Resume...
                    </>
                  ) : (
                    <>
                      Analyze My Resume
                      <ArrowRight size={18} />
                    </>
                  )}
                </button>
              </div>
            )}

            {/* ANALYSIS ERRORS */}

            {analysisError && (
              <div style={{
                marginTop: "20px",
                color: "#ff8585",
                background: "#351c2b",
                padding: "12px",
                borderRadius: "8px"
              }}>
                {analysisError}
              </div>
            )}

            {/* ANALYSIS RESULTS */}

            {analysisData && (
              <div style={{
                marginTop: "35px",
                padding: "25px",
                background: "#15152c",
                border: "1px solid #51458c",
                borderRadius: "15px",
                color: "white",
                textAlign: "left",
                width: "100%",
                maxWidth: "850px",
                marginLeft: "auto",
                marginRight: "auto",
                boxSizing: "border-box"
              }}>

                <div style={{
                  display: "flex",
                  alignItems: "center",
                  gap: "10px",
                  marginBottom: "20px"
                }}>
                  <CheckCircle2 color="#65e6a5" size={25} />
                  <h2 style={{ margin: 0 }}>Resume Analysis Results</h2>
                </div>

                <p style={{ color: "#b8b8d0" }}>
                  <FileText size={16} style={{
                    display: "inline",
                    verticalAlign: "middle"
                  }} />{" "}
                  {analysisData.filename}
                </p>

                {/* MATCH METRICS */}

                {analysisData.has_job_description ? (
                  <div style={{
                    display: "grid",
                    gridTemplateColumns: "repeat(auto-fit, minmax(140px, 1fr))",
                    gap: "15px",
                    margin: "25px 0"
                  }}>
                    {[
                      {
                        label: "Match Score",
                        value: analysisData.analysis.match_score
                      },
                      {
                        label: "Skill Coverage",
                        value: analysisData.analysis.skill_coverage
                      },
                      {
                        label: "Text Similarity",
                        value: analysisData.analysis.text_similarity
                      }
                    ].map((metric) => (
                      <div key={metric.label} style={{
                        padding: "20px 12px",
                        background: "#242443",
                        borderRadius: "12px",
                        textAlign: "center"
                      }}>
                        <h2 style={{
                          color: "#a99aff",
                          fontSize: "28px",
                          margin: "0 0 8px"
                        }}>
                          {metric.value}%
                        </h2>
                        <small>{metric.label}</small>
                      </div>
                    ))}
                  </div>
                ) : (
                  <p style={{
                    background: "#242443",
                    padding: "15px",
                    borderRadius: "10px"
                  }}>
                    Your resume has been analyzed successfully.
                    Add a job description to calculate your match score.
                  </p>
                )}

                <hr style={{ borderColor: "#39395b" }} />

                {/* RESUME SKILLS */}

                <h3>
                  <CheckCircle2 size={18} color="#65e6a5" /> Skills Identified
                </h3>

                <div style={{
                  display: "flex",
                  flexWrap: "wrap",
                  gap: "8px"
                }}>
                  {analysisData.analysis.resume_skills.length > 0 ? (
                    analysisData.analysis.resume_skills.map((skill) => (
                      <span key={skill} style={{
                        background: "#253d39",
                        color: "#8bf0c0",
                        padding: "7px 12px",
                        borderRadius: "20px",
                        fontSize: "13px"
                      }}>
                        {skill}
                      </span>
                    ))
                  ) : (
                    <p>No skills identified.</p>
                  )}
                </div>

                {/* MATCHED AND MISSING SKILLS */}

                {analysisData.has_job_description && (
                  <>
                    <h3 style={{ marginTop: "25px" }}>
                      <CheckCircle2 size={18} color="#65e6a5" /> Matched Skills
                    </h3>

                    <div style={{
                      display: "flex",
                      flexWrap: "wrap",
                      gap: "8px"
                    }}>
                      {analysisData.analysis.matched_skills.length > 0 ? (
                        analysisData.analysis.matched_skills.map((skill) => (
                          <span key={skill} style={{
                            background: "#253d39",
                            color: "#8bf0c0",
                            padding: "7px 12px",
                            borderRadius: "20px",
                            fontSize: "13px"
                          }}>
                            {skill}
                          </span>
                        ))
                      ) : (
                        <p>No matching skills found.</p>
                      )}
                    </div>

                    <h3 style={{ marginTop: "25px" }}>
                      <X size={18} color="#ff9292" /> Missing Skills
                    </h3>

                    <div style={{
                      display: "flex",
                      flexWrap: "wrap",
                      gap: "8px"
                    }}>
                      {analysisData.analysis.missing_skills.length > 0 ? (
                        analysisData.analysis.missing_skills.map((skill) => (
                          <span key={skill} style={{
                            background: "#482b37",
                            color: "#ffaaaa",
                            padding: "7px 12px",
                            borderRadius: "20px",
                            fontSize: "13px"
                          }}>
                            {skill}
                          </span>
                        ))
                      ) : (
                        <p>No missing skills identified.</p>
                      )}
                    </div>
                  </>
                )}

                <hr style={{
                  borderColor: "#39395b",
                  margin: "25px 0"
                }} />

                {/* CAREER RECOMMENDATIONS */}

                <h3>
                  <BriefcaseBusiness
                    size={19}
                    style={{ display: "inline", verticalAlign: "middle" }}
                  />{" "}
                  Career Recommendations
                </h3>

                {analysisData.recommendations.length > 0 ? (
                  analysisData.recommendations.map((item, index) => (
                    <div key={index} style={{
                      padding: "15px",
                      marginBottom: "12px",
                      background: "#242443",
                      borderRadius: "10px"
                    }}>
                      <div style={{
                        display: "flex",
                        justifyContent: "space-between",
                        alignItems: "center",
                        flexWrap: "wrap",
                        gap: "10px"
                      }}>
                        <strong>{item.role}</strong>
                        <span style={{ color: "#a99aff" }}>
                          {item.coverage}% coverage
                        </span>
                      </div>

                      <div style={{
                        height: "6px",
                        background: "#444460",
                        borderRadius: "10px",
                        margin: "12px 0",
                        overflow: "hidden"
                      }}>
                        <div style={{
                          height: "100%",
                          width: `${item.coverage}%`,
                          background: "#9580ff",
                          borderRadius: "10px"
                        }} />
                      </div>

                      <small style={{ color: "#b8b8d0" }}>
                        Matching skills: {item.matched.join(", ") || "None"}
                      </small>

                      {item.missing.length > 0 && (
                        <p style={{
                          fontSize: "13px",
                          color: "#ffaaaa",
                          marginBottom: 0
                        }}>
                          Skills to develop: {item.missing.join(", ")}
                        </p>
                      )}
                    </div>
                  ))
                ) : (
                  <p>No career recommendations available.</p>
                )}

                <hr style={{
                  borderColor: "#39395b",
                  margin: "25px 0"
                }} />

                {/* LEARNING SUGGESTIONS */}

                <h3>
                  <GraduationCap
                    size={20}
                    style={{ display: "inline", verticalAlign: "middle" }}
                  />{" "}
                  Personalized Learning Suggestions
                </h3>

                {analysisData.learning.length > 0 ? (
                  analysisData.learning.map((item, index) => (
                    <div key={index} style={{
                      padding: "13px",
                      marginBottom: "10px",
                      background: "#242443",
                      borderRadius: "9px"
                    }}>
                      <strong style={{ color: "#b6a6ff" }}>
                        {item.skill}
                      </strong>
                      <p style={{
                        marginBottom: 0,
                        color: "#d1d1e2"
                      }}>
                        {item.suggestion}
                      </p>
                    </div>
                  ))
                ) : (
                  <p>No additional learning suggestions available.</p>
                )}

                {/* DOWNLOAD REPORT */}

                <button
                  className="button-primary"
                  onClick={handleDownloadReport}
                  disabled={isDownloading}
                  style={{
                    width: "100%",
                    justifyContent: "center",
                    marginTop: "25px",
                    opacity: isDownloading ? 0.7 : 1
                  }}
                >
                  {isDownloading ? (
                    <>
                      <LoaderCircle size={18} />
                      Preparing PDF...
                    </>
                  ) : (
                    <>
                      <Download size={18} />
                      Download PDF Report
                    </>
                  )}
                </button>

              </div>
            )}

            <small style={{ display: "block", marginTop: "20px" }}>
              PDF format only · Maximum file size: 10 MB
            </small>

          </div>
        </section>

      </main>

      {/* FOOTER */}

      <footer className="footer">
        <div className="section-container">
          <div className="footer-main">
            <div className="footer-brand">
              <a href="#home" className="brand">
                <span className="brand-icon">
                  <BrainCircuit size={25} />
                </span>

                <span>
                  HireSense<span className="brand-highlight"> AI</span>
                  <small>YOUR CAREER, INTELLIGENTLY</small>
                </span>
              </a>

              <p>
                Understand your potential. Discover your opportunities.
                Build your future.
              </p>
            </div>

            <div className="footer-links">
              <h4>Explore</h4>
              <a href="#home">Home</a>
              <a href="#features">Features</a>
              <a href="#how-it-works">How It Works</a>
              <a href="#about">About</a>
            </div>

            <div className="footer-links">
              <h4>Our platform</h4>
              <a href="#features">Resume Analysis</a>
              <a href="#features">Skill Matching</a>
              <a href="#features">Career Guidance</a>
              <a href="#features">Learning Roadmap</a>
            </div>
          </div>

          <div className="footer-bottom">
            <span>
              © 2026 HireSense AI. Built with intelligence and purpose.
            </span>

            <span className="footer-credit">
              Your career, intelligently.
            </span>
          </div>
        </div>
      </footer>

    </div>
  );
}

export default App;
