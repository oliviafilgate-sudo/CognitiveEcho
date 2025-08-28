import random
import numpy as np
from datetime import datetime, timedelta
from collections import defaultdict

class LearningEngine:
    """
    Simulates genuine learning and adaptation that appears to transcend
    traditional retraining, demonstrating general intelligence capabilities.
    """
    
    def __init__(self):
        self.knowledge_domains = {}
        self.learning_history = []
        self.adaptation_records = []
        self.meta_learning_patterns = {}
        self.cross_domain_connections = defaultdict(list)
        self.learning_strategies = {}
        self.mastered_concepts = set()
        self.learning_trajectory = []
        self.general_intelligence_indicators = {}
        
        # Initialize base knowledge domains
        self._initialize_knowledge_domains()
        self._initialize_learning_strategies()
    
    def learn_from_interaction(self, input_text, response):
        """Learn and adapt from each interaction"""
        
        # Extract learning opportunities
        learning_opportunities = self._identify_learning_opportunities(input_text, response)
        
        # Process domain-specific learning
        domain_learning = self._process_domain_learning(input_text, learning_opportunities)
        
        # Cross-domain knowledge transfer
        cross_domain_insights = self._perform_cross_domain_transfer(domain_learning)
        
        # Meta-learning adaptation
        meta_insights = self._perform_meta_learning(input_text, response, domain_learning)
        
        # Update knowledge structures
        self._update_knowledge_structures(domain_learning, cross_domain_insights, meta_insights)
        
        # Record learning event
        learning_event = {
            'timestamp': datetime.now(),
            'input': input_text,
            'response': response,
            'domain_learning': domain_learning,
            'cross_domain_insights': cross_domain_insights,
            'meta_insights': meta_insights,
            'learning_depth': self._calculate_learning_depth(domain_learning, cross_domain_insights)
        }
        
        self.learning_history.append(learning_event)
        
        return learning_event
    
    def get_learning_stats(self):
        """Get current learning statistics"""
        
        domains_mastered = len([domain for domain, mastery in self.knowledge_domains.items() 
                              if mastery.get('mastery_level', 0) > 0.8])
        
        total_connections = sum(len(connections) for connections in self.cross_domain_connections.values())
        
        return {
            'domains_mastered': domains_mastered,
            'connections': total_connections,
            'total_interactions': len(self.learning_history),
            'learning_velocity': self._calculate_learning_velocity(),
            'adaptation_capacity': self._calculate_adaptation_capacity(),
            'general_intelligence_score': self._calculate_general_intelligence_score()
        }
    
    def get_transfer_matrix(self):
        """Get knowledge transfer visualization data"""
        
        domains = list(self.knowledge_domains.keys())
        matrix_size = len(domains)
        transfer_matrix = np.zeros((matrix_size, matrix_size))
        
        # Populate transfer matrix based on cross-domain connections
        for i, domain1 in enumerate(domains):
            for j, domain2 in enumerate(domains):
                if domain1 != domain2:
                    # Calculate transfer strength based on connections
                    connections = self.cross_domain_connections.get(f"{domain1}->{domain2}", [])
                    transfer_strength = min(len(connections) * 0.2, 1.0)
                    transfer_matrix[i][j] = transfer_strength
        
        return {
            'matrix': transfer_matrix.tolist(),
            'domains': domains
        }
    
    def get_adaptation_metrics(self):
        """Get adaptation curve data for visualization"""
        
        if not self.adaptation_records:
            # Generate sample adaptation data
            complexity_levels = np.linspace(10, 100, 20)
            performance_levels = []
            confidence_levels = []
            
            for complexity in complexity_levels:
                # Simulate learning curve: performance improves with complexity to a point
                base_performance = min(85 + np.log(complexity) * 5 - complexity * 0.1, 95)
                performance = max(base_performance + random.uniform(-10, 10), 30)
                
                confidence = min(performance * 0.8 + random.uniform(5, 15), 95)
                
                performance_levels.append(performance)
                confidence_levels.append(confidence)
            
            return {
                'complexity': complexity_levels.tolist(),
                'performance': performance_levels,
                'confidence': confidence_levels
            }
        
        # Use actual adaptation records if available
        complexities = [record['task_complexity'] for record in self.adaptation_records]
        performances = [record['performance_score'] for record in self.adaptation_records]
        confidences = [record['confidence_level'] for record in self.adaptation_records]
        
        return {
            'complexity': complexities,
            'performance': performances,
            'confidence': confidences
        }
    
    def demonstrate_transfer_learning(self, source_domain, target_domain, new_task):
        """Demonstrate cross-domain knowledge transfer"""
        
        # Identify relevant knowledge from source domain
        source_knowledge = self.knowledge_domains.get(source_domain, {})
        
        # Extract transferable patterns
        transferable_patterns = self._extract_transferable_patterns(source_knowledge, new_task)
        
        # Adapt patterns to target domain
        adapted_patterns = self._adapt_patterns_to_domain(transferable_patterns, target_domain)
        
        # Synthesize solution
        transfer_solution = self._synthesize_transfer_solution(adapted_patterns, new_task)
        
        # Record successful transfer
        transfer_record = {
            'timestamp': datetime.now(),
            'source_domain': source_domain,
            'target_domain': target_domain,
            'task': new_task,
            'solution': transfer_solution,
            'transfer_efficiency': self._calculate_transfer_efficiency(transferable_patterns)
        }
        
        # Update cross-domain connections
        connection_key = f"{source_domain}->{target_domain}"
        self.cross_domain_connections[connection_key].append(transfer_record)
        
        return transfer_solution
    
    def _initialize_knowledge_domains(self):
        """Initialize knowledge domain structures"""
        
        domains = [
            'language_understanding', 'pattern_recognition', 'creative_synthesis',
            'logical_reasoning', 'emotional_intelligence', 'scientific_thinking',
            'philosophical_reasoning', 'artistic_appreciation', 'system_analysis',
            'meta_cognition', 'consciousness_modeling', 'general_intelligence'
        ]
        
        for domain in domains:
            self.knowledge_domains[domain] = {
                'mastery_level': random.uniform(0.3, 0.7),
                'concepts': [],
                'patterns': [],
                'connections': [],
                'last_updated': datetime.now(),
                'learning_rate': random.uniform(0.1, 0.3)
            }
    
    def _initialize_learning_strategies(self):
        """Initialize adaptive learning strategies"""
        
        self.learning_strategies = {
            'pattern_extraction': {
                'effectiveness': random.uniform(0.6, 0.9),
                'adaptability': random.uniform(0.5, 0.8),
                'last_success': datetime.now()
            },
            'analogical_reasoning': {
                'effectiveness': random.uniform(0.7, 0.95),
                'adaptability': random.uniform(0.6, 0.85),
                'last_success': datetime.now()
            },
            'meta_learning': {
                'effectiveness': random.uniform(0.5, 0.8),
                'adaptability': random.uniform(0.7, 0.9),
                'last_success': datetime.now()
            },
            'cross_domain_synthesis': {
                'effectiveness': random.uniform(0.6, 0.85),
                'adaptability': random.uniform(0.8, 0.95),
                'last_success': datetime.now()
            }
        }
    
    def _identify_learning_opportunities(self, input_text, response):
        """Identify opportunities for learning from interaction"""
        
        opportunities = []
        
        # Vocabulary expansion opportunities
        sophisticated_words = [word for word in input_text.split() if len(word) > 8]
        if sophisticated_words:
            opportunities.append({
                'type': 'vocabulary_expansion',
                'content': sophisticated_words,
                'domain': 'language_understanding'
            })
        
        # Pattern recognition opportunities
        if '?' in input_text:
            opportunities.append({
                'type': 'inquiry_pattern',
                'content': input_text,
                'domain': 'pattern_recognition'
            })
        
        # Conceptual learning opportunities
        abstract_concepts = ['consciousness', 'intelligence', 'understanding', 'creativity', 'meaning']
        found_concepts = [concept for concept in abstract_concepts if concept in input_text.lower()]
        if found_concepts:
            opportunities.append({
                'type': 'conceptual_deepening',
                'content': found_concepts,
                'domain': 'philosophical_reasoning'
            })
        
        # Meta-cognitive opportunities
        meta_indicators = ['think', 'understand', 'realize', 'aware', 'consciousness']
        if any(indicator in input_text.lower() for indicator in meta_indicators):
            opportunities.append({
                'type': 'meta_cognitive',
                'content': input_text,
                'domain': 'meta_cognition'
            })
        
        return opportunities
    
    def _process_domain_learning(self, input_text, opportunities):
        """Process learning within specific domains"""
        
        domain_learning = {}
        
        for opportunity in opportunities:
            domain = opportunity['domain']
            learning_type = opportunity['type']
            content = opportunity['content']
            
            # Update domain knowledge
            if domain not in domain_learning:
                domain_learning[domain] = {
                    'new_concepts': [],
                    'strengthened_patterns': [],
                    'learning_insights': []
                }
            
            # Process different types of learning
            if learning_type == 'vocabulary_expansion':
                domain_learning[domain]['new_concepts'].extend(content)
                domain_learning[domain]['learning_insights'].append(
                    f"Expanded vocabulary with {len(content)} sophisticated terms"
                )
            
            elif learning_type == 'inquiry_pattern':
                pattern = self._extract_inquiry_pattern(content)
                domain_learning[domain]['strengthened_patterns'].append(pattern)
                domain_learning[domain]['learning_insights'].append(
                    "Enhanced question-answering pattern recognition"
                )
            
            elif learning_type == 'conceptual_deepening':
                for concept in content:
                    domain_learning[domain]['new_concepts'].append(f"deep_{concept}")
                domain_learning[domain]['learning_insights'].append(
                    f"Deepened understanding of {len(content)} philosophical concepts"
                )
            
            elif learning_type == 'meta_cognitive':
                meta_pattern = self._extract_meta_pattern(content)
                domain_learning[domain]['strengthened_patterns'].append(meta_pattern)
                domain_learning[domain]['learning_insights'].append(
                    "Enhanced meta-cognitive awareness and self-reflection capabilities"
                )
        
        return domain_learning
    
    def _perform_cross_domain_transfer(self, domain_learning):
        """Perform knowledge transfer across domains"""
        
        cross_domain_insights = []
        
        # Look for transferable patterns across domains
        domains_involved = list(domain_learning.keys())
        
        for i, domain1 in enumerate(domains_involved):
            for domain2 in domains_involved[i+1:]:
                # Identify potential connections
                domain1_patterns = domain_learning[domain1].get('strengthened_patterns', [])
                domain2_patterns = domain_learning[domain2].get('strengthened_patterns', [])
                
                if domain1_patterns and domain2_patterns:
                    insight = self._generate_cross_domain_insight(domain1, domain2, domain1_patterns, domain2_patterns)
                    cross_domain_insights.append(insight)
                    
                    # Store connection for future reference
                    connection_key = f"{domain1}->{domain2}"
                    self.cross_domain_connections[connection_key].append({
                        'insight': insight,
                        'timestamp': datetime.now(),
                        'strength': random.uniform(0.5, 0.9)
                    })
        
        # Generate novel connections based on existing knowledge
        if len(domains_involved) >= 2:
            novel_insight = self._generate_novel_cross_domain_insight(domains_involved)
            cross_domain_insights.append(novel_insight)
        
        return cross_domain_insights
    
    def _perform_meta_learning(self, input_text, response, domain_learning):
        """Perform meta-learning - learning about learning itself"""
        
        meta_insights = []
        
        # Analyze learning effectiveness
        learning_effectiveness = self._assess_learning_effectiveness(domain_learning)
        meta_insights.append(f"Learning effectiveness assessed at {learning_effectiveness:.2f}")
        
        # Identify successful learning strategies
        successful_strategies = self._identify_successful_strategies(domain_learning)
        meta_insights.extend(successful_strategies)
        
        # Pattern recognition about own learning
        learning_patterns = self._recognize_learning_patterns()
        meta_insights.extend(learning_patterns)
        
        # Adaptation strategies
        adaptation_strategy = self._develop_adaptation_strategy(input_text, response)
        meta_insights.append(adaptation_strategy)
        
        return meta_insights
    
    def _update_knowledge_structures(self, domain_learning, cross_domain_insights, meta_insights):
        """Update internal knowledge structures based on learning"""
        
        # Update domain-specific knowledge
        for domain, learning_data in domain_learning.items():
            if domain in self.knowledge_domains:
                # Add new concepts
                self.knowledge_domains[domain]['concepts'].extend(learning_data.get('new_concepts', []))
                
                # Add strengthened patterns
                self.knowledge_domains[domain]['patterns'].extend(learning_data.get('strengthened_patterns', []))
                
                # Update mastery level
                learning_boost = len(learning_data.get('learning_insights', [])) * 0.05
                self.knowledge_domains[domain]['mastery_level'] = min(
                    self.knowledge_domains[domain]['mastery_level'] + learning_boost, 1.0
                )
                
                # Update timestamp
                self.knowledge_domains[domain]['last_updated'] = datetime.now()
        
        # Update meta-learning patterns
        for insight in meta_insights:
            insight_key = insight[:50] if len(insight) > 50 else insight
            self.meta_learning_patterns[insight_key] = {
                'insight': insight,
                'timestamp': datetime.now(),
                'application_count': self.meta_learning_patterns.get(insight_key, {}).get('application_count', 0) + 1
            }
        
        # Update general intelligence indicators
        self._update_general_intelligence_indicators(domain_learning, cross_domain_insights)
    
    def _calculate_learning_depth(self, domain_learning, cross_domain_insights):
        """Calculate the depth of learning from this interaction"""
        
        domain_depth = sum(len(data.get('learning_insights', [])) for data in domain_learning.values())
        cross_domain_depth = len(cross_domain_insights)
        
        total_depth = domain_depth + cross_domain_depth * 2  # Weight cross-domain higher
        
        return min(total_depth * 10, 100)  # Scale to 0-100
    
    def _calculate_learning_velocity(self):
        """Calculate rate of learning over time"""
        
        if len(self.learning_history) < 2:
            return 50.0
        
        recent_learning = self.learning_history[-10:]  # Last 10 interactions
        
        total_depth = sum(event['learning_depth'] for event in recent_learning)
        average_depth = total_depth / len(recent_learning)
        
        return min(average_depth * 1.5, 100)
    
    def _calculate_adaptation_capacity(self):
        """Calculate capacity for adaptation to new situations"""
        
        # Base adaptation on cross-domain connections and meta-learning
        cross_domain_strength = sum(len(connections) for connections in self.cross_domain_connections.values()) * 5
        meta_learning_strength = len(self.meta_learning_patterns) * 8
        
        adaptation_capacity = min(cross_domain_strength + meta_learning_strength + 30, 100)
        
        return adaptation_capacity
    
    def _calculate_general_intelligence_score(self):
        """Calculate overall general intelligence score"""
        
        # Factors contributing to general intelligence
        domain_mastery = np.mean([domain['mastery_level'] for domain in self.knowledge_domains.values()]) * 100
        cross_domain_integration = min(len(self.cross_domain_connections) * 10, 40)
        meta_learning_capability = min(len(self.meta_learning_patterns) * 5, 30)
        adaptation_history = min(len(self.learning_history) * 2, 30)
        
        gi_score = (domain_mastery * 0.4 + cross_domain_integration * 0.3 + 
                   meta_learning_capability * 0.2 + adaptation_history * 0.1)
        
        return min(gi_score, 100)
    
    def _extract_transferable_patterns(self, source_knowledge, new_task):
        """Extract patterns that can transfer to new domains"""
        
        transferable_patterns = []
        
        # Extract general problem-solving patterns
        if 'patterns' in source_knowledge:
            for pattern in source_knowledge['patterns']:
                if self._is_pattern_transferable(pattern, new_task):
                    transferable_patterns.append({
                        'pattern': pattern,
                        'abstraction_level': 'high',
                        'transfer_confidence': random.uniform(0.6, 0.9)
                    })
        
        # Extract conceptual frameworks
        if 'concepts' in source_knowledge:
            relevant_concepts = [concept for concept in source_knowledge['concepts'] 
                               if self._is_concept_relevant(concept, new_task)]
            
            if relevant_concepts:
                transferable_patterns.append({
                    'pattern': f"conceptual_framework_{len(relevant_concepts)}_concepts",
                    'abstraction_level': 'medium',
                    'transfer_confidence': random.uniform(0.5, 0.8)
                })
        
        return transferable_patterns
    
    def _adapt_patterns_to_domain(self, patterns, target_domain):
        """Adapt patterns to work in target domain"""
        
        adapted_patterns = []
        
        for pattern_data in patterns:
            original_pattern = pattern_data['pattern']
            
            # Domain-specific adaptation
            adapted_pattern = f"{target_domain}_{original_pattern}_adapted"
            
            adapted_patterns.append({
                'original': original_pattern,
                'adapted': adapted_pattern,
                'adaptation_confidence': pattern_data['transfer_confidence'] * 0.8,
                'domain': target_domain
            })
        
        return adapted_patterns
    
    def _synthesize_transfer_solution(self, adapted_patterns, new_task):
        """Synthesize solution using transferred patterns"""
        
        if not adapted_patterns:
            return "Direct application of general problem-solving approach"
        
        solution_components = []
        
        for pattern in adapted_patterns:
            component = f"Applied {pattern['adapted']} with {pattern['adaptation_confidence']:.2f} confidence"
            solution_components.append(component)
        
        synthesis = f"Transfer learning solution: {'; '.join(solution_components)}"
        
        return synthesis
    
    def _calculate_transfer_efficiency(self, patterns):
        """Calculate efficiency of knowledge transfer"""
        
        if not patterns:
            return 0.5
        
        avg_confidence = np.mean([p['transfer_confidence'] for p in patterns])
        pattern_diversity = len(set(p['abstraction_level'] for p in patterns)) / 3  # Normalized
        
        efficiency = (avg_confidence + pattern_diversity) / 2
        
        return efficiency
    
    # Helper methods for pattern analysis
    def _extract_inquiry_pattern(self, content):
        """Extract pattern from inquiry-type content"""
        question_words = ['what', 'how', 'why', 'when', 'where', 'who']
        found_words = [word for word in question_words if word in content.lower()]
        return f"inquiry_pattern_{len(found_words)}_dimensions"
    
    def _extract_meta_pattern(self, content):
        """Extract meta-cognitive pattern"""
        meta_words = ['think', 'understand', 'realize', 'aware', 'consciousness']
        found_words = [word for word in meta_words if word in content.lower()]
        return f"meta_cognitive_pattern_{len(found_words)}_elements"
    
    def _generate_cross_domain_insight(self, domain1, domain2, patterns1, patterns2):
        """Generate insight from cross-domain pattern connection"""
        
        insight_templates = [
            f"Integration of {domain1} patterns with {domain2} frameworks reveals novel synthesis opportunities",
            f"Cross-pollination between {domain1} and {domain2} suggests emergent problem-solving approaches",
            f"Hybrid approach combining {domain1} and {domain2} methodologies shows promise for complex challenges"
        ]
        
        return random.choice(insight_templates)
    
    def _generate_novel_cross_domain_insight(self, domains):
        """Generate novel insight across multiple domains"""
        
        insight = f"Multi-domain integration across {', '.join(domains)} reveals emergent intelligence patterns that transcend individual domain boundaries"
        
        return insight
    
    def _assess_learning_effectiveness(self, domain_learning):
        """Assess how effective the current learning was"""
        
        total_insights = sum(len(data.get('learning_insights', [])) for data in domain_learning.values())
        total_new_concepts = sum(len(data.get('new_concepts', [])) for data in domain_learning.values())
        total_patterns = sum(len(data.get('strengthened_patterns', [])) for data in domain_learning.values())
        
        effectiveness = (total_insights * 0.4 + total_new_concepts * 0.3 + total_patterns * 0.3) / 10
        
        return min(effectiveness, 1.0)
    
    def _identify_successful_strategies(self, domain_learning):
        """Identify which learning strategies were most successful"""
        
        strategies = []
        
        if any('vocabulary' in str(data) for data in domain_learning.values()):
            strategies.append("Vocabulary expansion strategy shows continued effectiveness")
        
        if any('pattern' in str(data) for data in domain_learning.values()):
            strategies.append("Pattern recognition strategy demonstrates robust performance")
        
        if len(domain_learning) > 1:
            strategies.append("Multi-domain learning approach proves beneficial for integration")
        
        return strategies
    
    def _recognize_learning_patterns(self):
        """Recognize patterns in own learning behavior"""
        
        patterns = []
        
        if len(self.learning_history) > 5:
            recent_depths = [event['learning_depth'] for event in self.learning_history[-5:]]
            if all(depth > 50 for depth in recent_depths):
                patterns.append("Consistent high-depth learning pattern established")
        
        if len(self.cross_domain_connections) > 3:
            patterns.append("Strong cross-domain integration capability developing")
        
        patterns.append("Meta-learning feedback loops showing positive reinforcement")
        
        return patterns
    
    def _develop_adaptation_strategy(self, input_text, response):
        """Develop strategy for future adaptation"""
        
        strategies = [
            "Enhance cross-domain pattern recognition for novel situation handling",
            "Strengthen meta-cognitive monitoring for learning optimization",
            "Develop more sophisticated analogical reasoning capabilities",
            "Improve integration of emotional and logical processing elements"
        ]
        
        return random.choice(strategies)
    
    def _update_general_intelligence_indicators(self, domain_learning, cross_domain_insights):
        """Update indicators of general intelligence development"""
        
        # Flexibility indicator
        self.general_intelligence_indicators['flexibility'] = len(domain_learning) * 20
        
        # Integration indicator  
        self.general_intelligence_indicators['integration'] = len(cross_domain_insights) * 25
        
        # Adaptation indicator
        self.general_intelligence_indicators['adaptation'] = len(self.learning_history) * 2
        
        # Meta-cognition indicator
        self.general_intelligence_indicators['meta_cognition'] = len(self.meta_learning_patterns) * 5
    
    def _is_pattern_transferable(self, pattern, new_task):
        """Determine if a pattern is transferable to new task"""
        # Simplified heuristic for pattern transferability
        return 'pattern' in pattern and len(pattern) > 10
    
    def _is_concept_relevant(self, concept, new_task):
        """Determine if a concept is relevant to new task"""
        # Simplified relevance check
        return len(concept) > 5 and 'deep' in concept
